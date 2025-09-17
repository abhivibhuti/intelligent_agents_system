"""Streamlit UI for the Intelligent Agents System"""

import streamlit as st
import pandas as pd
import json
import os
from pathlib import Path
import time
from typing import Dict, Any, List
import uuid

# Import our system components
import sys
sys.path.append(str(Path(__file__).parent.parent))

from agents.data_analysis_agent import DataAnalysisAgent
from agents.base_agent import AgentTask
from utils.azure_openai_client import AzureOpenAIClient
from utils.data_processor import DataProcessor
from utils.visualization_helper import VisualizationHelper
from config import settings

# Page configuration
st.set_page_config(
    page_title="Intelligent Multi-Agent System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #2196F3 0%, #21CBF3 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 30px;
    }
    .agent-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #ddd;
        margin: 10px 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 15px;
        border-radius: 8px;
        text-align: center;
        margin: 5px;
    }
    .status-success {
        background: #d4edda;
        color: #155724;
        padding: 10px;
        border-radius: 5px;
        border: 1px solid #c3e6cb;
    }
    .status-error {
        background: #f8d7da;
        color: #721c24;
        padding: 10px;
        border-radius: 5px;
        border: 1px solid #f5c6cb;
    }
    .sidebar-section {
        background: #f8f9fa;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'agents' not in st.session_state:
    st.session_state.agents = {}
if 'azure_client' not in st.session_state:
    st.session_state.azure_client = None
if 'task_history' not in st.session_state:
    st.session_state.task_history = []
if 'uploaded_files' not in st.session_state:
    st.session_state.uploaded_files = {}

def initialize_azure_client(api_key: str, endpoint: str) -> bool:
    """Initialize Azure OpenAI client"""
    try:
        client = AzureOpenAIClient(api_key=api_key, endpoint=endpoint)
        if client.is_configured():
            st.session_state.azure_client = client
            return True
    except Exception as e:
        st.error(f"Failed to initialize Azure OpenAI client: {str(e)}")
    return False

def initialize_agents():
    """Initialize all agents"""
    if st.session_state.azure_client:
        try:
            st.session_state.agents = {
                'data_analysis': DataAnalysisAgent(
                    openai_client=st.session_state.azure_client
                ),
                # Add other agents as they are implemented
            }
            return True
        except Exception as e:
            st.error(f"Failed to initialize agents: {str(e)}")
            return False
    return False

def save_uploaded_file(uploaded_file, upload_dir: str = "uploads") -> str:
    """Save uploaded file and return path"""
    Path(upload_dir).mkdir(exist_ok=True)
    
    # Generate unique filename
    timestamp = int(time.time())
    filename = f"{timestamp}_{uploaded_file.name}"
    file_path = Path(upload_dir) / filename
    
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    return str(file_path)

def main():
    """Main Streamlit application"""
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🤖 Intelligent Multi-Agent System</h1>
        <p>Data Analysis, Visualization, Documentation & Coding Assistant</p>
        <p><em>Powered by Azure OpenAI GPT-4o</em></p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar for configuration
    with st.sidebar:
        st.markdown("## ⚙️ Configuration")
        
        # Azure OpenAI Configuration
        with st.expander("🔑 Azure OpenAI Setup", expanded=not st.session_state.azure_client):
            api_key = st.text_input("API Key", type="password", help="Your Azure OpenAI API key")
            endpoint = st.text_input("Endpoint", help="Your Azure OpenAI endpoint URL")
            
            if st.button("Connect", type="primary"):
                if api_key and endpoint:
                    if initialize_azure_client(api_key, endpoint):
                        st.success("✅ Connected successfully!")
                        if initialize_agents():
                            st.success("✅ Agents initialized!")
                        st.rerun()
                else:
                    st.error("Please provide both API key and endpoint")
        
        # Connection Status
        if st.session_state.azure_client:
            st.markdown("""
            <div class="status-success">
                ✅ Azure OpenAI Connected<br>
                🤖 Agents Ready
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="status-error">
                ❌ Azure OpenAI Not Connected<br>
                Please configure your credentials above
            </div>
            """, unsafe_allow_html=True)
        
        # File Upload Section
        st.markdown("## 📁 Data Upload")
        with st.expander("Upload Files"):
            uploaded_files = st.file_uploader(
                "Choose files",
                type=['csv', 'xlsx', 'xls', 'json'],
                accept_multiple_files=True,
                help="Upload datasets for analysis"
            )
            
            if uploaded_files:
                for uploaded_file in uploaded_files:
                    if uploaded_file.name not in st.session_state.uploaded_files:
                        file_path = save_uploaded_file(uploaded_file)
                        st.session_state.uploaded_files[uploaded_file.name] = file_path
                        st.success(f"✅ {uploaded_file.name} uploaded")
        
        # Uploaded files display
        if st.session_state.uploaded_files:
            st.markdown("### 📋 Uploaded Files")
            for filename, filepath in st.session_state.uploaded_files.items():
                st.text(f"📄 {filename}")
    
    # Main content area
    if not st.session_state.azure_client:
        st.warning("⚠️ Please configure Azure OpenAI credentials in the sidebar to begin.")
        return
    
    # Agent Selection Tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Data Analysis", 
        "📖 Data Storytelling", 
        "📋 Document Generation", 
        "🔍 Gap Analysis",
        "📈 Dashboard"
    ])
    
    with tab1:
        data_analysis_interface()
    
    with tab2:
        st.info("🚧 Data Storytelling Agent - Coming Soon!")
        st.markdown("""
        **Planned Features:**
        - Generate compelling data narratives
        - Create executive summaries
        - Performance story generation
        - Customer success stories
        - Transformation case studies
        """)
    
    with tab3:
        st.info("🚧 Document Generation Agent - Coming Soon!")
        st.markdown("""
        **Planned Features:**
        - Auto-generate BRD templates
        - Create FRD documents
        - Generate SRS specifications
        - Multi-document requirement packs
        - Stakeholder-ready briefings
        """)
    
    with tab4:
        st.info("🚧 Gap Analysis Agent - Coming Soon!")
        st.markdown("""
        **Planned Features:**
        - Requirement gap identification
        - Cross-document analysis
        - Compliance gap assessment
        - Quality assurance gaps
        - Stakeholder-ready gap reports
        """)
    
    with tab5:
        dashboard_interface()

def data_analysis_interface():
    """Interface for Data Analysis Agent"""
    
    st.markdown("## 📊 Data Analysis Agent")
    st.markdown("Analyze datasets to extract meaningful insights and create dashboard narrations.")
    
    if 'data_analysis' not in st.session_state.agents:
        st.error("Data Analysis Agent not initialized. Please check your Azure OpenAI configuration.")
        return
    
    agent = st.session_state.agents['data_analysis']
    
    # Task Selection
    col1, col2 = st.columns([2, 1])
    
    with col1:
        task_type = st.selectbox(
            "Select Analysis Type",
            options=[
                "dashboard_narration",
                "trend_analysis",
                "data_quality_assessment", 
                "statistical_analysis",
                "correlation_analysis",
                "visualization_recommendation",
                "data_overview",
                "comparative_analysis"
            ],
            format_func=lambda x: x.replace('_', ' ').title()
        )
    
    with col2:
        priority = st.selectbox("Priority", ["high", "medium", "low"])
    
    # Task Parameters
    with st.expander("📋 Task Parameters", expanded=True):
        params = {}
        
        if task_type == "dashboard_narration":
            params['narration_type'] = st.selectbox(
                "Narration Type",
                ["executive_summary", "stakeholder_summary", "performance_analysis", "dual_version_summary", "presentation_script"]
            )
            params['audience'] = st.selectbox("Target Audience", ["executives", "managers", "analysts", "stakeholders"])
            params['key_metrics'] = st.text_input("Key Metrics Focus", placeholder="e.g., revenue, conversion, churn")
        
        elif task_type == "trend_analysis":
            params['analysis_type'] = st.selectbox(
                "Analysis Type",
                ["customer_acquisition", "quarterly_performance", "seasonal_trends", "performance_hypothesis", "saas_metrics_interpretation"]
            )
            params['time_period'] = st.text_input("Time Period", placeholder="e.g., last 12 months, Q1-Q4 2024")
            params['key_variables'] = st.text_input("Key Variables", placeholder="e.g., sales, users, revenue")
        
        elif task_type == "data_quality_assessment":
            params['check_completeness'] = st.checkbox("Check Completeness", value=True)
            params['check_consistency'] = st.checkbox("Check Consistency", value=True)
            params['check_accuracy'] = st.checkbox("Check Accuracy", value=True)
            params['check_validity'] = st.checkbox("Check Validity", value=True)
        
        elif task_type == "statistical_analysis":
            params['confidence_level'] = st.slider("Confidence Level", 0.80, 0.99, 0.95, 0.01)
            params['statistical_tests'] = st.selectbox("Statistical Tests", ["auto", "descriptive", "inferential", "all"])
            params['focus_variables'] = st.text_input("Focus Variables", placeholder="Leave empty for all numeric variables")
        
        elif task_type == "correlation_analysis":
            params['correlation_threshold'] = st.slider("Correlation Threshold", 0.1, 1.0, 0.7, 0.1)
        
        elif task_type == "visualization_recommendation":
            params['dashboard_type'] = st.selectbox("Dashboard Type", ["executive", "operational", "analytical"])
            params['platform'] = st.selectbox("Target Platform", ["Power BI", "Tableau", "HTML/JavaScript"])
            params['audience_level'] = st.selectbox("Audience Level", ["business users", "analysts", "executives"])
        
        elif task_type == "data_overview":
            params['analysis_depth'] = st.selectbox("Analysis Depth", ["basic", "standard", "comprehensive"])
        
        elif task_type == "comparative_analysis":
            params['comparison_focus'] = st.selectbox("Comparison Focus", ["comprehensive", "structure", "quality", "content"])
    
    # Data Source Selection
    st.markdown("### 📁 Data Source")
    
    data_source = st.radio(
        "Select Data Source",
        ["Upload File", "Use Previously Uploaded", "Sample Data"]
    )
    
    input_data = {}
    
    if data_source == "Upload File":
        uploaded_file = st.file_uploader(
            "Choose a file", 
            type=['csv', 'xlsx', 'xls', 'json'],
            key=f"upload_{task_type}"
        )
        if uploaded_file:
            file_path = save_uploaded_file(uploaded_file)
            input_data['file_path'] = file_path
            
            # Show preview
            try:
                df = pd.read_csv(file_path) if file_path.endswith('.csv') else pd.read_excel(file_path)
                st.markdown("#### 👀 Data Preview")
                st.dataframe(df.head())
                st.info(f"Dataset shape: {df.shape[0]} rows × {df.shape[1]} columns")
            except Exception as e:
                st.error(f"Error reading file: {str(e)}")
    
    elif data_source == "Use Previously Uploaded" and st.session_state.uploaded_files:
        selected_file = st.selectbox(
            "Select File",
            list(st.session_state.uploaded_files.keys())
        )
        if selected_file:
            input_data['file_path'] = st.session_state.uploaded_files[selected_file]
            
            # Show preview
            try:
                file_path = st.session_state.uploaded_files[selected_file]
                df = pd.read_csv(file_path) if file_path.endswith('.csv') else pd.read_excel(file_path)
                st.markdown("#### 👀 Data Preview")
                st.dataframe(df.head())
                st.info(f"Dataset shape: {df.shape[0]} rows × {df.shape[1]} columns")
            except Exception as e:
                st.error(f"Error reading file: {str(e)}")
    
    elif data_source == "Sample Data":
        # Generate sample data
        import numpy as np
        np.random.seed(42)
        sample_df = pd.DataFrame({
            'date': pd.date_range('2024-01-01', periods=100),
            'revenue': np.random.normal(10000, 2000, 100).cumsum(),
            'customers': np.random.poisson(50, 100).cumsum(),
            'conversion_rate': np.random.uniform(0.02, 0.08, 100),
            'category': np.random.choice(['A', 'B', 'C'], 100),
            'region': np.random.choice(['North', 'South', 'East', 'West'], 100)
        })
        
        # Save sample data
        sample_path = "uploads/sample_data.csv"
        Path("uploads").mkdir(exist_ok=True)
        sample_df.to_csv(sample_path, index=False)
        input_data['file_path'] = sample_path
        
        st.markdown("#### 👀 Sample Data Preview")
        st.dataframe(sample_df.head())
        st.info(f"Sample dataset shape: {sample_df.shape[0]} rows × {sample_df.shape[1]} columns")
    
    # Additional Context
    with st.expander("📝 Additional Context (Optional)"):
        business_context = st.text_area(
            "Business Context",
            placeholder="Provide any business context, objectives, or specific questions you want answered..."
        )
        if business_context:
            params['business_context'] = business_context
    
    # Execute Analysis
    if st.button("🚀 Run Analysis", type="primary", use_container_width=True):
        if not input_data:
            st.error("Please select a data source")
            return
        
        # Create task
        task = AgentTask(
            task_id=str(uuid.uuid4()),
            task_type=task_type,
            description=f"Perform {task_type.replace('_', ' ')} analysis",
            input_data=input_data,
            parameters=params,
            priority=priority
        )
        
        # Show progress
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        status_text.text("Initializing analysis...")
        progress_bar.progress(10)
        
        try:
            status_text.text("Processing data...")
            progress_bar.progress(30)
            
            # Execute task
            response = agent.process_task(task)
            
            progress_bar.progress(80)
            status_text.text("Generating insights...")
            
            # Add to history
            st.session_state.task_history.append({
                'task': task,
                'response': response,
                'timestamp': time.time()
            })
            
            progress_bar.progress(100)
            status_text.text("Analysis complete!")
            
            # Display results
            display_analysis_results(response)
            
        except Exception as e:
            st.error(f"Analysis failed: {str(e)}")
        finally:
            progress_bar.empty()
            status_text.empty()

def display_analysis_results(response):
    """Display analysis results"""
    
    # Status indicator
    if response.status == "success":
        st.success("✅ Analysis completed successfully!")
    elif response.status == "error":
        st.error(f"❌ Analysis failed: {response.error_message}")
        return
    else:
        st.warning("⚠️ Analysis completed with warnings")
    
    # Main results
    st.markdown("## 📋 Analysis Results")
    
    # Executive Summary
    if response.result:
        main_content = None
        for key, value in response.result.items():
            if isinstance(value, str) and len(value) > 100:
                main_content = value
                break
        
        if main_content:
            st.markdown("### 📊 Analysis Summary")
            st.markdown(main_content)
    
    # Insights
    if response.insights:
        st.markdown("### 💡 Key Insights")
        for i, insight in enumerate(response.insights, 1):
            st.markdown(f"{i}. {insight}")
    
    # Recommendations
    if response.recommendations:
        st.markdown("### 🎯 Recommendations")
        for i, recommendation in enumerate(response.recommendations, 1):
            st.markdown(f"{i}. {recommendation}")
    
    # Detailed Results
    with st.expander("📊 Detailed Results", expanded=False):
        if response.result:
            for key, value in response.result.items():
                if isinstance(value, dict):
                    st.markdown(f"**{key.replace('_', ' ').title()}:**")
                    st.json(value)
                elif isinstance(value, (list, tuple)):
                    st.markdown(f"**{key.replace('_', ' ').title()}:**")
                    for item in value:
                        st.write(f"- {item}")
                elif not isinstance(value, str) or len(value) <= 100:
                    st.markdown(f"**{key.replace('_', ' ').title()}:** {value}")
    
    # Metadata
    with st.expander("ℹ️ Analysis Metadata"):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Execution Time", f"{response.execution_time:.2f}s")
        with col2:
            st.metric("Tokens Used", response.tokens_used)
        with col3:
            st.metric("Status", response.status.title())
        
        if response.metadata:
            st.json(response.metadata)
    
    # Download option
    if st.button("💾 Download Results"):
        results_data = {
            'task_id': response.task_id,
            'analysis_type': response.metadata.get('analysis_type', 'unknown'),
            'timestamp': response.created_at.isoformat(),
            'results': response.result,
            'insights': response.insights,
            'recommendations': response.recommendations,
            'metadata': response.metadata
        }
        
        json_str = json.dumps(results_data, indent=2, default=str)
        st.download_button(
            label="Download as JSON",
            data=json_str,
            file_name=f"analysis_results_{response.task_id[:8]}.json",
            mime="application/json"
        )

def dashboard_interface():
    """Dashboard interface showing system overview"""
    
    st.markdown("## 📈 System Dashboard")
    
    # System Status
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>🤖</h3>
            <h2>4</h2>
            <p>Agents Available</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        tasks_count = len(st.session_state.task_history)
        st.markdown(f"""
        <div class="metric-card">
            <h3>📊</h3>
            <h2>{tasks_count}</h2>
            <p>Tasks Completed</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        files_count = len(st.session_state.uploaded_files)
        st.markdown(f"""
        <div class="metric-card">
            <h3>📁</h3>
            <h2>{files_count}</h2>
            <p>Files Uploaded</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        connection_status = "✅ Connected" if st.session_state.azure_client else "❌ Disconnected"
        st.markdown(f"""
        <div class="metric-card">
            <h3>🔗</h3>
            <h2>{connection_status}</h2>
            <p>Azure OpenAI</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Recent Activity
    if st.session_state.task_history:
        st.markdown("## 📋 Recent Activity")
        
        recent_tasks = sorted(st.session_state.task_history, key=lambda x: x['timestamp'], reverse=True)[:5]
        
        for task_data in recent_tasks:
            task = task_data['task']
            response = task_data['response']
            timestamp = pd.to_datetime(task_data['timestamp'], unit='s')
            
            with st.expander(f"📊 {task.task_type.replace('_', ' ').title()} - {timestamp.strftime('%Y-%m-%d %H:%M')}"):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.write(f"**Description:** {task.description}")
                    st.write(f"**Status:** {response.status}")
                    if response.insights:
                        st.write(f"**Key Insight:** {response.insights[0]}")
                
                with col2:
                    st.metric("Execution Time", f"{response.execution_time:.2f}s")
                    st.metric("Tokens Used", response.tokens_used)
    
    # Agent Performance
    if 'data_analysis' in st.session_state.agents:
        st.markdown("## 🎯 Agent Performance")
        
        agent = st.session_state.agents['data_analysis']
        metrics = agent.get_performance_metrics()
        
        if metrics.get('total_tasks', 0) > 0:
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    "Success Rate",
                    f"{metrics['success_rate']:.1f}%",
                    delta=None
                )
            
            with col2:
                st.metric(
                    "Avg Execution Time",
                    f"{metrics['average_execution_time']:.2f}s",
                    delta=None
                )
            
            with col3:
                st.metric(
                    "Insights Generated",
                    metrics['insights_generated'],
                    delta=None
                )
        else:
            st.info("No performance data available yet. Run some analyses to see metrics.")

if __name__ == "__main__":
    main()
