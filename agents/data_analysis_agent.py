"""Data Analysis Agent for the Intelligent Agents System"""

import time
import json
from typing import Dict, List, Any, Optional, Union
from pathlib import Path
import pandas as pd

from .base_agent import BaseAgent, AgentTask, AgentResponse
from ..prompts.data_analysis_prompts import (
    DASHBOARD_NARRATION_PROMPTS,
    TREND_INTERPRETATION_PROMPTS,
    DATA_QUALITY_PROMPTS,
    VISUALIZATION_PROMPTS
)

class DataAnalysisAgent(BaseAgent):
    """Agent specialized in data analysis and reporting dashboard narration"""
    
    def __init__(self, **kwargs):
        """Initialize the Data Analysis Agent"""
        super().__init__(agent_type="data_analysis", **kwargs)
        self.supported_tasks = [
            "dashboard_narration",
            "trend_analysis", 
            "data_quality_assessment",
            "statistical_analysis",
            "correlation_analysis",
            "visualization_recommendation",
            "data_overview",
            "comparative_analysis"
        ]
    
    def get_system_prompt(self) -> str:
        """Get the system prompt for the data analysis agent"""
        return """You are an expert data analyst and business intelligence specialist. Your role is to:

1. Analyze datasets to extract meaningful insights and patterns
2. Create executive-level dashboard narrations and briefings
3. Interpret trends and their business implications
4. Assess data quality and provide recommendations
5. Recommend appropriate visualizations for different data types
6. Generate statistical analysis and correlation insights
7. Provide actionable recommendations based on data findings

Your responses should be:
- Clear and business-focused
- Backed by data evidence
- Include specific metrics and statistics
- Provide actionable insights and recommendations
- Explain complex statistical concepts in accessible language
- Consider the business context and implications

Always structure your analysis with:
- Executive Summary
- Key Findings
- Detailed Analysis
- Insights and Implications  
- Actionable Recommendations
"""
    
    def get_capabilities(self) -> List[str]:
        """Get list of capabilities for this agent"""
        return [
            "Dashboard narration and executive briefings",
            "Trend analysis and interpretation", 
            "Data quality assessment and recommendations",
            "Statistical analysis and correlation identification",
            "Visualization recommendations",
            "Comparative analysis across datasets",
            "Business impact assessment",
            "Performance metrics interpretation",
            "Data storytelling for stakeholders"
        ]
    
    def process_task(self, task: AgentTask) -> AgentResponse:
        """Process a data analysis task"""
        start_time = time.time()
        
        if not self.validate_task(task):
            return self.create_error_response(task, "Invalid task format")
        
        try:
            # Add task to history
            self.task_history.append(task)
            
            # Route to appropriate handler based on task type
            if task.task_type == "dashboard_narration":
                result = self._handle_dashboard_narration(task)
            elif task.task_type == "trend_analysis":
                result = self._handle_trend_analysis(task)
            elif task.task_type == "data_quality_assessment":
                result = self._handle_data_quality_assessment(task)
            elif task.task_type == "statistical_analysis":
                result = self._handle_statistical_analysis(task)
            elif task.task_type == "correlation_analysis":
                result = self._handle_correlation_analysis(task)
            elif task.task_type == "visualization_recommendation":
                result = self._handle_visualization_recommendation(task)
            elif task.task_type == "data_overview":
                result = self._handle_data_overview(task)
            elif task.task_type == "comparative_analysis":
                result = self._handle_comparative_analysis(task)
            else:
                return self.create_error_response(
                    task, 
                    f"Unsupported task type: {task.task_type}. Supported types: {self.supported_tasks}"
                )
            
            execution_time = time.time() - start_time
            
            # Create response
            response = AgentResponse(
                task_id=task.task_id,
                agent_type=self.agent_type,
                status="success",
                result=result["result"],
                insights=result.get("insights", []),
                recommendations=result.get("recommendations", []),
                metadata=result.get("metadata", {}),
                execution_time=execution_time,
                tokens_used=result.get("tokens_used", 0)
            )
            
            # Add to history
            self.response_history.append(response)
            
            return response
            
        except Exception as e:
            execution_time = time.time() - start_time
            self.logger.error(f"Error processing task {task.task_id}: {str(e)}")
            return self.create_error_response(task, str(e), execution_time)
    
    def _handle_dashboard_narration(self, task: AgentTask) -> Dict[str, Any]:
        """Handle dashboard narration tasks"""
        
        # Load data if file path provided
        data_context = self._load_and_analyze_data(task.input_data)
        
        # Determine narration type
        narration_type = task.parameters.get("narration_type", "executive_summary")
        
        # Get appropriate prompt
        if narration_type in DASHBOARD_NARRATION_PROMPTS:
            base_prompt = DASHBOARD_NARRATION_PROMPTS[narration_type]
        else:
            base_prompt = DASHBOARD_NARRATION_PROMPTS["executive_summary"]
        
        # Construct context-aware prompt
        user_prompt = f"""
        Please create a dashboard narration based on the following data analysis:
        
        {base_prompt}
        
        Additional Context:
        - Narration Type: {narration_type}
        - Target Audience: {task.parameters.get('audience', 'executives')}
        - Key Metrics Focus: {task.parameters.get('key_metrics', 'all available metrics')}
        
        Please provide:
        1. Executive Summary (2-3 sentences)
        2. Key Performance Indicators analysis
        3. Notable trends and anomalies
        4. Business implications
        5. Recommended actions
        """
        
        # Get AI response
        ai_response = self.create_ai_completion(
            user_prompt=user_prompt,
            context=data_context["summary"] if data_context else None
        )
        
        # Extract insights and recommendations
        insights = self.extract_insights_from_response(ai_response.content)
        recommendations = self.extract_recommendations_from_response(ai_response.content)
        
        return {
            "result": {
                "narration_type": narration_type,
                "dashboard_narration": ai_response.content,
                "target_audience": task.parameters.get('audience', 'executives'),
                "data_summary": data_context["summary"] if data_context else None
            },
            "insights": insights,
            "recommendations": recommendations,
            "metadata": {
                "prompt_type": narration_type,
                "data_processed": bool(data_context)
            },
            "tokens_used": ai_response.tokens_used
        }
    
    def _handle_trend_analysis(self, task: AgentTask) -> Dict[str, Any]:
        """Handle trend analysis tasks"""
        
        # Load and analyze data
        data_context = self._load_and_analyze_data(task.input_data)
        
        # Determine analysis type
        analysis_type = task.parameters.get("analysis_type", "customer_acquisition")
        
        # Get appropriate prompt
        if analysis_type in TREND_INTERPRETATION_PROMPTS:
            base_prompt = TREND_INTERPRETATION_PROMPTS[analysis_type]
        else:
            base_prompt = TREND_INTERPRETATION_PROMPTS["customer_acquisition"]
        
        # Perform statistical trend analysis if data available
        statistical_analysis = None
        if data_context and data_context.get("dataframe") is not None:
            statistical_analysis = self.data_processor.perform_statistical_analysis(
                data_context["dataframe"]
            )
        
        # Construct prompt
        user_prompt = f"""
        Please perform trend analysis based on the following:
        
        {base_prompt}
        
        Analysis Focus:
        - Analysis Type: {analysis_type}
        - Time Period: {task.parameters.get('time_period', 'available data range')}
        - Key Variables: {task.parameters.get('key_variables', 'all numeric variables')}
        
        Provide:
        1. Trend identification and patterns
        2. Statistical significance assessment
        3. Business context and implications
        4. Forecasting insights if applicable
        5. Risk and opportunity identification
        """
        
        # Include statistical analysis in context
        context = data_context["summary"] if data_context else ""
        if statistical_analysis:
            context += f"\\n\\nStatistical Analysis Results:\\n{json.dumps(statistical_analysis, indent=2, default=str)}"
        
        # Get AI response
        ai_response = self.create_ai_completion(
            user_prompt=user_prompt,
            context=context
        )
        
        # Extract insights and recommendations
        insights = self.extract_insights_from_response(ai_response.content)
        recommendations = self.extract_recommendations_from_response(ai_response.content)
        
        # Add statistical insights
        if statistical_analysis and statistical_analysis.get("insights"):
            insights.extend(statistical_analysis["insights"])
        
        return {
            "result": {
                "analysis_type": analysis_type,
                "trend_analysis": ai_response.content,
                "statistical_analysis": statistical_analysis,
                "time_period": task.parameters.get('time_period', 'available data range')
            },
            "insights": insights,
            "recommendations": recommendations,
            "metadata": {
                "analysis_type": analysis_type,
                "statistical_methods_used": list(statistical_analysis.keys()) if statistical_analysis else []
            },
            "tokens_used": ai_response.tokens_used
        }
    
    def _handle_data_quality_assessment(self, task: AgentTask) -> Dict[str, Any]:
        """Handle data quality assessment tasks"""
        
        # Load and analyze data
        data_context = self._load_and_analyze_data(task.input_data)
        
        if not data_context or data_context.get("dataframe") is None:
            return {
                "result": {"error": "No data provided for quality assessment"},
                "insights": ["Data quality assessment requires dataset input"],
                "recommendations": ["Please provide a dataset for analysis"],
                "metadata": {},
                "tokens_used": 0
            }
        
        df = data_context["dataframe"]
        
        # Perform comprehensive data quality analysis
        data_overview = self.data_processor.get_data_overview(df)
        
        # Get AI assessment
        prompt = DATA_QUALITY_PROMPTS["data_validation"]
        
        user_prompt = f"""
        Please assess the data quality based on the following analysis:
        
        {prompt}
        
        Focus Areas:
        - Completeness: {task.parameters.get('check_completeness', True)}
        - Consistency: {task.parameters.get('check_consistency', True)}
        - Accuracy: {task.parameters.get('check_accuracy', True)}
        - Validity: {task.parameters.get('check_validity', True)}
        
        Provide:
        1. Overall data quality score (1-10)
        2. Critical issues identification
        3. Impact assessment for each issue
        4. Prioritized improvement recommendations
        5. Data cleaning strategy
        """
        
        # Prepare context with data overview
        context = f"Data Overview Analysis:\\n{json.dumps(data_overview, indent=2, default=str)}"
        
        # Get AI response
        ai_response = self.create_ai_completion(
            user_prompt=user_prompt,
            context=context
        )
        
        # Extract insights and recommendations
        insights = self.extract_insights_from_response(ai_response.content)
        recommendations = self.extract_recommendations_from_response(ai_response.content)
        
        # Add data quality insights
        if data_overview.get("data_quality", {}).get("consistency_issues"):
            insights.extend([f"Data issue: {issue}" for issue in data_overview["data_quality"]["consistency_issues"]])
        
        return {
            "result": {
                "data_quality_assessment": ai_response.content,
                "data_overview": data_overview,
                "quality_score": data_overview["data_quality"]["completeness_score"],
                "issues_found": data_overview["data_quality"]["consistency_issues"],
                "dataset_shape": df.shape
            },
            "insights": insights,
            "recommendations": recommendations,
            "metadata": {
                "assessment_focus": [k for k, v in task.parameters.items() if k.startswith('check_') and v],
                "total_records": len(df),
                "total_columns": len(df.columns)
            },
            "tokens_used": ai_response.tokens_used
        }
    
    def _handle_statistical_analysis(self, task: AgentTask) -> Dict[str, Any]:
        """Handle statistical analysis tasks"""
        
        # Load and analyze data
        data_context = self._load_and_analyze_data(task.input_data)
        
        if not data_context or data_context.get("dataframe") is None:
            return {
                "result": {"error": "No data provided for statistical analysis"},
                "insights": ["Statistical analysis requires dataset input"],
                "recommendations": ["Please provide a dataset for analysis"],
                "metadata": {},
                "tokens_used": 0
            }
        
        df = data_context["dataframe"]
        
        # Perform statistical analysis
        statistical_analysis = self.data_processor.perform_statistical_analysis(df)
        
        # Get AI interpretation
        prompt = DATA_QUALITY_PROMPTS["statistical_analysis"]
        
        user_prompt = f"""
        Please interpret the following statistical analysis results:
        
        {prompt}
        
        Analysis Parameters:
        - Confidence Level: {task.parameters.get('confidence_level', 0.95)}
        - Statistical Tests: {task.parameters.get('statistical_tests', 'auto')}
        - Focus Variables: {task.parameters.get('focus_variables', 'all numeric')}
        
        Provide:
        1. Statistical significance interpretation
        2. Distribution analysis insights
        3. Correlation findings and implications
        4. Outlier analysis and recommendations
        5. Business statistical insights
        """
        
        # Prepare context
        context = f"Statistical Analysis Results:\\n{json.dumps(statistical_analysis, indent=2, default=str)}"
        
        # Get AI response
        ai_response = self.create_ai_completion(
            user_prompt=user_prompt,
            context=context
        )
        
        # Extract insights and recommendations
        insights = self.extract_insights_from_response(ai_response.content)
        recommendations = self.extract_recommendations_from_response(ai_response.content)
        
        # Add statistical insights from analysis
        if statistical_analysis.get("insights"):
            insights.extend(statistical_analysis["insights"])
        
        return {
            "result": {
                "statistical_interpretation": ai_response.content,
                "statistical_analysis": statistical_analysis,
                "confidence_level": task.parameters.get('confidence_level', 0.95),
                "dataset_shape": df.shape
            },
            "insights": insights,
            "recommendations": recommendations,
            "metadata": {
                "analysis_methods": list(statistical_analysis.keys()),
                "numeric_variables": len(df.select_dtypes(include=['number']).columns),
                "categorical_variables": len(df.select_dtypes(include=['object']).columns)
            },
            "tokens_used": ai_response.tokens_used
        }
    
    def _handle_correlation_analysis(self, task: AgentTask) -> Dict[str, Any]:
        """Handle correlation analysis tasks"""
        
        # Load and analyze data
        data_context = self._load_and_analyze_data(task.input_data)
        
        if not data_context or data_context.get("dataframe") is None:
            return {
                "result": {"error": "No data provided for correlation analysis"},
                "insights": ["Correlation analysis requires dataset input"],
                "recommendations": ["Please provide a dataset with numeric variables"],
                "metadata": {},
                "tokens_used": 0
            }
        
        df = data_context["dataframe"]
        numeric_cols = df.select_dtypes(include=['number']).columns
        
        if len(numeric_cols) < 2:
            return {
                "result": {"error": "Insufficient numeric variables for correlation analysis"},
                "insights": ["Correlation analysis requires at least 2 numeric variables"],
                "recommendations": ["Ensure dataset contains multiple numeric columns"],
                "metadata": {},
                "tokens_used": 0
            }
        
        # Calculate correlations
        correlation_matrix = df[numeric_cols].corr()
        
        # Perform statistical analysis to get correlation insights
        statistical_analysis = self.data_processor.perform_statistical_analysis(df)
        
        # Create visualization recommendation
        viz_analysis = self.visualization_helper.analyze_data_for_visualization(df)
        
        user_prompt = f"""
        Please analyze the correlation matrix and provide insights:
        
        Variables analyzed: {list(numeric_cols)}
        Correlation threshold: {task.parameters.get('correlation_threshold', 0.7)}
        
        Provide:
        1. Strong correlation identification and interpretation
        2. Business implications of correlations found
        3. Multicollinearity assessment
        4. Causation vs correlation warnings
        5. Recommendations for further analysis
        """
        
        # Prepare context with correlation data
        context = f"Correlation Matrix:\\n{correlation_matrix.to_string()}\\n\\n"
        context += f"Statistical Analysis:\\n{json.dumps(statistical_analysis.get('correlation_analysis', {}), indent=2, default=str)}"
        
        # Get AI response
        ai_response = self.create_ai_completion(
            user_prompt=user_prompt,
            context=context
        )
        
        # Extract insights and recommendations
        insights = self.extract_insights_from_response(ai_response.content)
        recommendations = self.extract_recommendations_from_response(ai_response.content)
        
        # Add correlation-specific insights
        strong_corrs = statistical_analysis.get("correlation_analysis", {}).get("strong_correlations", [])
        for corr in strong_corrs:
            insights.append(f"Strong correlation found: {corr['variable1']} and {corr['variable2']} (r={corr['correlation']:.3f})")
        
        return {
            "result": {
                "correlation_analysis": ai_response.content,
                "correlation_matrix": correlation_matrix.to_dict(),
                "strong_correlations": strong_corrs,
                "visualization_recommendations": viz_analysis.get("recommended_charts", {}).get("correlation", {}),
                "variables_analyzed": list(numeric_cols)
            },
            "insights": insights,
            "recommendations": recommendations,
            "metadata": {
                "correlation_threshold": task.parameters.get('correlation_threshold', 0.7),
                "variables_count": len(numeric_cols),
                "strong_correlations_found": len(strong_corrs)
            },
            "tokens_used": ai_response.tokens_used
        }
    
    def _handle_visualization_recommendation(self, task: AgentTask) -> Dict[str, Any]:
        """Handle visualization recommendation tasks"""
        
        # Load and analyze data
        data_context = self._load_and_analyze_data(task.input_data)
        
        if not data_context or data_context.get("dataframe") is None:
            return {
                "result": {"error": "No data provided for visualization analysis"},
                "insights": ["Visualization recommendations require dataset input"],
                "recommendations": ["Please provide a dataset for analysis"],
                "metadata": {},
                "tokens_used": 0
            }
        
        df = data_context["dataframe"]
        
        # Analyze data for visualization
        viz_analysis = self.visualization_helper.analyze_data_for_visualization(df)
        
        # Get AI recommendations
        prompt = VISUALIZATION_PROMPTS["chart_recommendation"]
        
        user_prompt = f"""
        Based on the dataset analysis, please provide visualization recommendations:
        
        {prompt}
        
        Dashboard Type: {task.parameters.get('dashboard_type', 'executive')}
        Target Platform: {task.parameters.get('platform', 'Power BI')}
        Audience Level: {task.parameters.get('audience_level', 'business users')}
        
        Provide:
        1. Primary visualization recommendations with rationale
        2. Dashboard layout suggestions
        3. Interactive elements recommendations
        4. Color scheme and design guidelines
        5. Implementation guidance for the target platform
        """
        
        # Prepare context with visualization analysis
        context = f"Visualization Analysis:\\n{json.dumps(viz_analysis, indent=2, default=str)}"
        
        # Get AI response
        ai_response = self.create_ai_completion(
            user_prompt=user_prompt,
            context=context
        )
        
        # Extract insights and recommendations
        insights = self.extract_insights_from_response(ai_response.content)
        recommendations = self.extract_recommendations_from_response(ai_response.content)
        
        # Add visualization-specific insights
        if viz_analysis.get("insights"):
            insights.extend(viz_analysis["insights"])
        
        return {
            "result": {
                "visualization_recommendations": ai_response.content,
                "recommended_charts": viz_analysis["recommended_charts"],
                "dashboard_layout": viz_analysis["dashboard_layout"],
                "dataset_characteristics": viz_analysis["dataset_info"],
                "platform": task.parameters.get('platform', 'Power BI')
            },
            "insights": insights,
            "recommendations": recommendations,
            "metadata": {
                "dashboard_type": task.parameters.get('dashboard_type', 'executive'),
                "target_platform": task.parameters.get('platform', 'Power BI'),
                "chart_types_recommended": len(viz_analysis["recommended_charts"])
            },
            "tokens_used": ai_response.tokens_used
        }
    
    def _handle_data_overview(self, task: AgentTask) -> Dict[str, Any]:
        """Handle data overview tasks"""
        
        # Load and analyze data
        data_context = self._load_and_analyze_data(task.input_data)
        
        if not data_context or data_context.get("dataframe") is None:
            return {
                "result": {"error": "No data provided for overview analysis"},
                "insights": ["Data overview requires dataset input"],
                "recommendations": ["Please provide a dataset for analysis"],
                "metadata": {},
                "tokens_used": 0
            }
        
        df = data_context["dataframe"]
        
        # Get comprehensive data overview
        data_overview = self.data_processor.get_data_overview(df)
        
        user_prompt = f"""
        Please provide a comprehensive data overview and initial assessment:
        
        Dataset Shape: {df.shape}
        Analysis Depth: {task.parameters.get('analysis_depth', 'standard')}
        
        Provide:
        1. Dataset summary and characteristics
        2. Data quality initial assessment
        3. Key variables identification
        4. Potential analysis opportunities
        5. Recommended next steps for deeper analysis
        """
        
        # Prepare context
        context = f"Data Overview Analysis:\\n{json.dumps(data_overview, indent=2, default=str)}"
        
        # Get AI response
        ai_response = self.create_ai_completion(
            user_prompt=user_prompt,
            context=context
        )
        
        # Extract insights and recommendations
        insights = self.extract_insights_from_response(ai_response.content)
        recommendations = self.extract_recommendations_from_response(ai_response.content)
        
        return {
            "result": {
                "data_overview": ai_response.content,
                "detailed_analysis": data_overview,
                "dataset_shape": df.shape,
                "data_types": df.dtypes.to_dict(),
                "summary_statistics": df.describe().to_dict()
            },
            "insights": insights,
            "recommendations": recommendations,
            "metadata": {
                "analysis_depth": task.parameters.get('analysis_depth', 'standard'),
                "total_records": len(df),
                "total_columns": len(df.columns),
                "numeric_columns": len(df.select_dtypes(include=['number']).columns),
                "categorical_columns": len(df.select_dtypes(include=['object']).columns)
            },
            "tokens_used": ai_response.tokens_used
        }
    
    def _handle_comparative_analysis(self, task: AgentTask) -> Dict[str, Any]:
        """Handle comparative analysis between datasets"""
        
        # Load multiple datasets if provided
        datasets = {}
        
        if "datasets" in task.input_data:
            for name, data_info in task.input_data["datasets"].items():
                if "file_path" in data_info:
                    try:
                        df = self.data_processor.load_data(data_info["file_path"])
                        datasets[name] = df
                    except Exception as e:
                        self.logger.warning(f"Failed to load dataset {name}: {str(e)}")
        
        if len(datasets) < 2:
            return {
                "result": {"error": "Comparative analysis requires at least 2 datasets"},
                "insights": ["Please provide multiple datasets for comparison"],
                "recommendations": ["Upload at least 2 datasets to enable comparative analysis"],
                "metadata": {},
                "tokens_used": 0
            }
        
        # Perform relationship analysis
        relationships = self.data_processor.find_relationships(datasets)
        
        # Get individual dataset overviews
        dataset_overviews = {}
        for name, df in datasets.items():
            dataset_overviews[name] = self.data_processor.get_data_overview(df)
        
        user_prompt = f"""
        Please perform comparative analysis between the following datasets:
        
        Datasets: {list(datasets.keys())}
        Comparison Focus: {task.parameters.get('comparison_focus', 'comprehensive')}
        
        Provide:
        1. Dataset structure comparison
        2. Data quality comparison
        3. Common patterns identification
        4. Join/merge opportunities assessment
        5. Recommendations for data integration or separate analysis
        """
        
        # Prepare context
        context = f"Relationship Analysis:\\n{json.dumps(relationships, indent=2, default=str)}\\n\\n"
        context += f"Dataset Overviews:\\n{json.dumps(dataset_overviews, indent=2, default=str)}"
        
        # Get AI response
        ai_response = self.create_ai_completion(
            user_prompt=user_prompt,
            context=context
        )
        
        # Extract insights and recommendations
        insights = self.extract_insights_from_response(ai_response.content)
        recommendations = self.extract_recommendations_from_response(ai_response.content)
        
        # Add relationship insights
        if relationships.get("recommendations"):
            recommendations.extend(relationships["recommendations"])
        
        return {
            "result": {
                "comparative_analysis": ai_response.content,
                "relationship_analysis": relationships,
                "dataset_overviews": dataset_overviews,
                "datasets_compared": list(datasets.keys()),
                "dataset_shapes": {name: df.shape for name, df in datasets.items()}
            },
            "insights": insights,
            "recommendations": recommendations,
            "metadata": {
                "comparison_focus": task.parameters.get('comparison_focus', 'comprehensive'),
                "datasets_count": len(datasets),
                "potential_joins": len(relationships.get("potential_joins", []))
            },
            "tokens_used": ai_response.tokens_used
        }
    
    def _load_and_analyze_data(self, input_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Load and perform basic analysis on input data"""
        
        if not input_data:
            return None
        
        # Check if file path is provided
        if "file_path" in input_data:
            try:
                df = self.data_processor.load_data(input_data["file_path"])
                
                # Basic analysis
                summary = f"""
                Dataset Shape: {df.shape}
                Columns: {list(df.columns)}
                Data Types: {df.dtypes.to_dict()}
                Missing Values: {df.isnull().sum().to_dict()}
                Sample Data: {df.head().to_dict()}
                """
                
                return {
                    "dataframe": df,
                    "summary": summary,
                    "file_path": input_data["file_path"]
                }
                
            except Exception as e:
                self.logger.error(f"Failed to load data: {str(e)}")
                return None
        
        # Check if raw data is provided
        elif "raw_data" in input_data:
            try:
                import pandas as pd
                df = pd.DataFrame(input_data["raw_data"])
                
                summary = f"""
                Dataset Shape: {df.shape}
                Columns: {list(df.columns)}
                Data Types: {df.dtypes.to_dict()}
                Sample Data: {df.head().to_dict()}
                """
                
                return {
                    "dataframe": df,
                    "summary": summary,
                    "source": "raw_data"
                }
                
            except Exception as e:
                self.logger.error(f"Failed to process raw data: {str(e)}")
                return None
        
        return None
