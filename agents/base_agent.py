"""Base Agent Class for the Intelligent Agents System"""

import logging
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional, Union
from pathlib import Path
from datetime import datetime
from pydantic import BaseModel, Field

from ..utils.azure_openai_client import AzureOpenAIClient, ChatMessage, ChatResponse
from ..utils.data_processor import DataProcessor
from ..utils.visualization_helper import VisualizationHelper
from ..config import settings

logger = logging.getLogger(__name__)

class AgentTask(BaseModel):
    """Task model for agent operations"""
    task_id: str = Field(description="Unique identifier for the task")
    task_type: str = Field(description="Type of task to perform")
    description: str = Field(description="Description of the task")
    input_data: Dict[str, Any] = Field(default_factory=dict, description="Input data for the task")
    parameters: Dict[str, Any] = Field(default_factory=dict, description="Task parameters")
    priority: str = Field(default="medium", description="Task priority (high, medium, low)")
    created_at: datetime = Field(default_factory=datetime.now, description="Task creation timestamp")
    status: str = Field(default="pending", description="Task status")

class AgentResponse(BaseModel):
    """Response model for agent operations"""
    task_id: str = Field(description="Task identifier")
    agent_type: str = Field(description="Type of agent that processed the task")
    status: str = Field(description="Response status (success, error, partial)")
    result: Dict[str, Any] = Field(description="Task result data")
    insights: List[str] = Field(default_factory=list, description="Generated insights")
    recommendations: List[str] = Field(default_factory=list, description="Actionable recommendations")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")
    execution_time: float = Field(description="Execution time in seconds")
    tokens_used: int = Field(default=0, description="Tokens used for AI processing")
    error_message: Optional[str] = Field(default=None, description="Error message if any")
    created_at: datetime = Field(default_factory=datetime.now, description="Response creation timestamp")

class BaseAgent(ABC):
    """Base class for all intelligent agents in the system"""
    
    def __init__(self, 
                 agent_type: str,
                 openai_client: Optional[AzureOpenAIClient] = None,
                 data_processor: Optional[DataProcessor] = None,
                 visualization_helper: Optional[VisualizationHelper] = None):
        """Initialize the base agent
        
        Args:
            agent_type: Type identifier for this agent
            openai_client: Azure OpenAI client instance
            data_processor: Data processing utility instance
            visualization_helper: Visualization utility instance
        """
        self.agent_type = agent_type
        self.openai_client = openai_client or AzureOpenAIClient()
        self.data_processor = data_processor or DataProcessor()
        self.visualization_helper = visualization_helper or VisualizationHelper()
        
        # Agent state and configuration
        self.task_history: List[AgentTask] = []
        self.response_history: List[AgentResponse] = []
        self.configuration = self._load_configuration()
        
        # Setup logging
        self.logger = logging.getLogger(f"{__name__}.{agent_type}")
        
        self.logger.info(f"Initialized {agent_type} agent")
    
    def _load_configuration(self) -> Dict[str, Any]:
        """Load agent-specific configuration
        
        Returns:
            Configuration dictionary
        """
        from ..config import AGENT_CONFIGS
        return AGENT_CONFIGS.get(self.agent_type, {})
    
    @abstractmethod
    def get_system_prompt(self) -> str:
        """Get the system prompt for this agent
        
        Returns:
            System prompt string
        """
        pass
    
    @abstractmethod
    def process_task(self, task: AgentTask) -> AgentResponse:
        """Process a task and return response
        
        Args:
            task: Task to process
            
        Returns:
            Agent response
        """
        pass
    
    def validate_task(self, task: AgentTask) -> bool:
        """Validate if the task can be processed by this agent
        
        Args:
            task: Task to validate
            
        Returns:
            True if task is valid for this agent
        """
        # Basic validation - subclasses can override
        required_fields = ['task_id', 'task_type', 'description']
        for field in required_fields:
            if not getattr(task, field, None):
                self.logger.error(f"Missing required field: {field}")
                return False
        return True
    
    def create_ai_completion(self, 
                           user_prompt: str, 
                           context: Optional[str] = None,
                           temperature: Optional[float] = None,
                           max_tokens: Optional[int] = None) -> ChatResponse:
        """Create an AI completion using the agent's system prompt
        
        Args:
            user_prompt: User prompt/question
            context: Optional context information
            temperature: Model temperature override
            max_tokens: Token limit override
            
        Returns:
            Chat response from AI
        """
        if not self.openai_client.is_configured():
            raise Exception("Azure OpenAI client is not configured")
        
        # Create conversation
        messages = self.openai_client.create_conversation(
            system_prompt=self.get_system_prompt(),
            user_message=user_prompt,
            context=context
        )
        
        # Get response
        response = self.openai_client.create_chat_completion(
            messages=messages,
            agent_type=self.agent_type,
            temperature=temperature,
            max_tokens=max_tokens
        )
        
        return response
    
    def extract_insights_from_response(self, response_content: str) -> List[str]:
        """Extract insights from AI response content
        
        Args:
            response_content: AI response content
            
        Returns:
            List of extracted insights
        """
        insights = []
        
        # Look for common insight patterns
        insight_indicators = [
            "insight:", "key finding:", "important:", "notable:",
            "observation:", "conclusion:", "analysis shows:"
        ]
        
        lines = response_content.split('\n')
        for line in lines:
            line_lower = line.lower().strip()
            if any(indicator in line_lower for indicator in insight_indicators):
                # Clean up the insight
                insight = line.strip()
                if insight and len(insight) > 10:  # Minimum length check
                    insights.append(insight)
        
        # If no specific insights found, extract bullet points or numbered items
        if not insights:
            for line in lines:
                line = line.strip()
                if (line.startswith('•') or line.startswith('-') or 
                    line.startswith('*') or (len(line) > 2 and line[1] == '.')):
                    if len(line) > 10:
                        insights.append(line)
        
        return insights[:10]  # Limit to top 10 insights
    
    def extract_recommendations_from_response(self, response_content: str) -> List[str]:
        """Extract recommendations from AI response content
        
        Args:
            response_content: AI response content
            
        Returns:
            List of extracted recommendations
        """
        recommendations = []
        
        # Look for recommendation patterns
        recommendation_indicators = [
            "recommend:", "suggestion:", "should:", "consider:",
            "action:", "next step:", "improvement:", "opportunity:"
        ]
        
        lines = response_content.split('\n')
        for line in lines:
            line_lower = line.lower().strip()
            if any(indicator in line_lower for indicator in recommendation_indicators):
                recommendation = line.strip()
                if recommendation and len(recommendation) > 10:
                    recommendations.append(recommendation)
        
        # Look for imperative sentences (action-oriented)
        if not recommendations:
            for line in lines:
                line = line.strip()
                if (line.startswith('•') or line.startswith('-') or 
                    line.startswith('*') or (len(line) > 2 and line[1] == '.')):
                    # Check if it's action-oriented
                    action_words = ['implement', 'create', 'develop', 'improve', 
                                  'optimize', 'analyze', 'review', 'consider']
                    if any(word in line.lower() for word in action_words):
                        if len(line) > 10:
                            recommendations.append(line)
        
        return recommendations[:10]  # Limit to top 10 recommendations
    
    def create_error_response(self, 
                            task: AgentTask, 
                            error_message: str, 
                            execution_time: float = 0.0) -> AgentResponse:
        """Create an error response for failed task processing
        
        Args:
            task: The task that failed
            error_message: Error description
            execution_time: Time spent before error
            
        Returns:
            Error response
        """
        return AgentResponse(
            task_id=task.task_id,
            agent_type=self.agent_type,
            status="error",
            result={"error": error_message},
            execution_time=execution_time,
            error_message=error_message
        )
    
    def save_task_history(self, output_path: Union[str, Path]) -> None:
        """Save task and response history to file
        
        Args:
            output_path: Path to save history
        """
        history_data = {
            'agent_type': self.agent_type,
            'total_tasks': len(self.task_history),
            'total_responses': len(self.response_history),
            'tasks': [task.model_dump() for task in self.task_history],
            'responses': [response.model_dump() for response in self.response_history]
        }
        
        output_path = Path(output_path)
        
        if output_path.suffix.lower() == '.json':
            import json
            with open(output_path, 'w') as f:
                json.dump(history_data, f, indent=2, default=str)
        else:
            # Save as CSV for analysis
            import pandas as pd
            
            # Tasks DataFrame
            tasks_df = pd.DataFrame([task.model_dump() for task in self.task_history])
            tasks_df.to_csv(output_path.with_suffix('.tasks.csv'), index=False)
            
            # Responses DataFrame
            responses_df = pd.DataFrame([response.model_dump() for response in self.response_history])
            responses_df.to_csv(output_path.with_suffix('.responses.csv'), index=False)
        
        self.logger.info(f"Task history saved to {output_path}")
    
    def get_performance_metrics(self) -> Dict[str, Any]:
        """Get performance metrics for this agent
        
        Returns:
            Dictionary containing performance metrics
        """
        if not self.response_history:
            return {'status': 'no_data', 'message': 'No task history available'}
        
        successful_tasks = [r for r in self.response_history if r.status == 'success']
        error_tasks = [r for r in self.response_history if r.status == 'error']
        
        total_execution_time = sum(r.execution_time for r in self.response_history)
        total_tokens = sum(r.tokens_used for r in self.response_history)
        
        metrics = {
            'total_tasks': len(self.response_history),
            'successful_tasks': len(successful_tasks),
            'error_tasks': len(error_tasks),
            'success_rate': len(successful_tasks) / len(self.response_history) * 100,
            'average_execution_time': total_execution_time / len(self.response_history),
            'total_tokens_used': total_tokens,
            'average_tokens_per_task': total_tokens / len(self.response_history) if self.response_history else 0,
            'insights_generated': sum(len(r.insights) for r in successful_tasks),
            'recommendations_generated': sum(len(r.recommendations) for r in successful_tasks)
        }
        
        return metrics
    
    def reset_history(self) -> None:
        """Reset task and response history"""
        self.task_history.clear()
        self.response_history.clear()
        self.logger.info("Agent history reset")
    
    def get_agent_info(self) -> Dict[str, Any]:
        """Get information about this agent
        
        Returns:
            Agent information dictionary
        """
        return {
            'agent_type': self.agent_type,
            'configuration': self.configuration,
            'capabilities': self.get_capabilities(),
            'status': 'ready' if self.openai_client.is_configured() else 'not_configured',
            'task_history_count': len(self.task_history),
            'response_history_count': len(self.response_history)
        }
    
    @abstractmethod
    def get_capabilities(self) -> List[str]:
        """Get list of capabilities for this agent
        
        Returns:
            List of capability descriptions
        """
        pass
    
    def format_output_for_user(self, response: AgentResponse) -> str:
        """Format the agent response for user-friendly display
        
        Args:
            response: Agent response to format
            
        Returns:
            Formatted string for display
        """
        output = []
        
        # Header
        output.append(f"## {self.agent_type.replace('_', ' ').title()} Results\n")
        
        # Status
        status_emoji = "✅" if response.status == "success" else "❌" if response.status == "error" else "⚠️"
        output.append(f"**Status:** {status_emoji} {response.status.title()}\n")
        
        # Error handling
        if response.error_message:
            output.append(f"**Error:** {response.error_message}\n")
            return "\n".join(output)
        
        # Main result
        if response.result:
            output.append("### Analysis Results\n")
            for key, value in response.result.items():
                if isinstance(value, (list, dict)):
                    continue  # Skip complex objects in summary
                output.append(f"- **{key.replace('_', ' ').title()}:** {value}")
            output.append("")
        
        # Insights
        if response.insights:
            output.append("### Key Insights\n")
            for i, insight in enumerate(response.insights, 1):
                output.append(f"{i}. {insight}")
            output.append("")
        
        # Recommendations
        if response.recommendations:
            output.append("### Recommendations\n")
            for i, recommendation in enumerate(response.recommendations, 1):
                output.append(f"{i}. {recommendation}")
            output.append("")
        
        # Metadata
        if response.metadata:
            output.append("### Additional Information\n")
            for key, value in response.metadata.items():
                if isinstance(value, (str, int, float, bool)):
                    output.append(f"- **{key.replace('_', ' ').title()}:** {value}")
        
        # Performance info
        output.append(f"\n---\n*Execution time: {response.execution_time:.2f}s | Tokens used: {response.tokens_used}*")
        
        return "\n".join(output)
