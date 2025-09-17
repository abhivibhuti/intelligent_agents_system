# 🤖 Intelligent Multi-Agent System

A comprehensive intelligent multi-agent system for data analysis, visualization, documentation, and coding assistance, powered by Azure OpenAI GPT-4o.

## 🌟 Features

### ✅ Currently Available
- **📊 Data Analysis & Reporting Dashboard Narration**
  - Executive-level dashboard briefings
  - Trend analysis and interpretation
  - Data quality assessment
  - Statistical analysis and correlation identification
  - Visualization recommendations
  - Comparative analysis across datasets

### 🚧 Coming Soon
- **📖 Data Storytelling**
  - Compelling data narratives
  - Executive summaries
  - Customer success stories
  - Transformation case studies

- **📋 Document Generation**
  - Auto-generate BRD templates
  - Create FRD documents
  - Generate SRS specifications
  - Multi-document requirement packs

- **🔍 Gap Analysis**
  - Requirement gap identification
  - Cross-document analysis
  - Compliance gap assessment
  - Quality assurance gaps

## 🏗️ Architecture

```
intelligent_agents_system/
├── agents/                 # Agent implementations
│   ├── base_agent.py      # Base agent class
│   ├── data_analysis_agent.py    # Data analysis specialist
│   └── ...                # Other specialized agents
├── prompts/               # AI prompts for each agent
│   ├── data_analysis_prompts.py
│   ├── storytelling_prompts.py
│   └── ...
├── templates/             # Document templates
│   ├── BRD_template.md
│   ├── FRD_template.md
│   └── SRS_template.md
├── utils/                 # Utility classes
│   ├── azure_openai_client.py   # Azure OpenAI integration
│   ├── data_processor.py        # Data processing utilities
│   └── visualization_helper.py  # Visualization assistance
├── ui/                    # User interfaces
│   └── streamlit_app.py   # Streamlit web interface
├── config.py             # Configuration settings
├── main.py              # Main entry point
└── requirements.txt     # Dependencies
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Azure OpenAI API access with GPT-4o deployment

### Installation

1. **Clone or download the system**
   ```bash
   # Navigate to the project directory
   cd intelligent_agents_system
   ```

2. **Setup environment and install dependencies**
   ```bash
   python main.py --setup
   ```

3. **Validate installation**
   ```bash
   python main.py --validate
   ```

4. **Start the application**
   ```bash
   python main.py
   ```

The application will automatically open in your browser at `http://localhost:8501`

### Manual Installation

If the automatic setup doesn't work, install manually:

```bash
# Install dependencies
pip install -r requirements.txt

# Create necessary directories
mkdir uploads outputs logs

# Run the application
python main.py
```

## ⚙️ Configuration

### Azure OpenAI Setup

1. **Get your Azure OpenAI credentials:**
   - API Key
   - Endpoint URL
   - Ensure you have GPT-4o deployment access

2. **Configure in the web interface:**
   - Open the sidebar in the web application
   - Enter your API Key and Endpoint
   - Click "Connect"

### Environment Variables (Optional)

You can also set environment variables for automatic configuration:

```bash
export IAS_AZURE_OPENAI_API_KEY="your-api-key"
export IAS_AZURE_OPENAI_ENDPOINT="your-endpoint"
export IAS_AZURE_OPENAI_DEPLOYMENT_NAME="gpt-4o"
```

## 📊 Usage Guide

### Data Analysis Workflow

1. **Upload Data**
   - Use the sidebar to upload CSV, Excel, or JSON files
   - Or use the sample data for testing

2. **Select Analysis Type**
   - **Dashboard Narration**: Create executive briefings and stakeholder summaries
   - **Trend Analysis**: Identify patterns and business implications
   - **Data Quality Assessment**: Evaluate completeness, consistency, and accuracy
   - **Statistical Analysis**: Perform comprehensive statistical analysis
   - **Correlation Analysis**: Identify relationships between variables
   - **Visualization Recommendation**: Get suggestions for charts and dashboards
   - **Data Overview**: Get comprehensive dataset summary
   - **Comparative Analysis**: Compare multiple datasets

3. **Configure Parameters**
   - Set analysis-specific parameters
   - Define target audience and focus areas
   - Add business context if needed

4. **Run Analysis**
   - Click "Run Analysis" to start processing
   - View real-time progress
   - Get comprehensive results with insights and recommendations

### Example Use Cases

#### Executive Dashboard Narration
```
Input: Monthly sales data
Output: Executive summary highlighting key KPIs, trends, and actionable insights
Audience: C-suite executives
```

#### Trend Analysis
```
Input: Customer acquisition data over time
Output: Seasonal patterns, growth trends, and business implications
Focus: Customer acquisition effectiveness
```

#### Data Quality Assessment
```
Input: CRM dataset
Output: Completeness score, data issues, and cleaning recommendations
Purpose: Prepare data for analysis
```

## 🎯 Agent Capabilities

### Data Analysis Agent

**Core Functions:**
- Dashboard narration and executive briefings
- Trend analysis and interpretation
- Data quality assessment and recommendations
- Statistical analysis and correlation identification
- Visualization recommendations
- Comparative analysis across datasets

**Supported Analysis Types:**
- Executive summaries and stakeholder briefings
- Performance dashboards narration
- Trend interpretation with business context
- Data quality assessment with improvement recommendations
- Statistical analysis with business insights
- Correlation analysis with relationship identification
- Visualization recommendations for different platforms
- Comprehensive data overviews
- Multi-dataset comparative analysis

**Output Formats:**
- Structured analysis reports
- Executive summaries
- Key insights and findings
- Actionable recommendations
- Visualization guidance
- Power BI implementation steps

## 📈 Dashboard and Visualization

### Power BI Integration

The system provides step-by-step guidance for creating Power BI dashboards:

1. **Data Preparation Steps**
   - Import and clean data recommendations
   - Data type conversions
   - Relationship establishment

2. **Visualization Recommendations**
   - Appropriate chart types for your data
   - Dashboard layout suggestions
   - Interactive elements design

3. **DAX Formulas**
   - Pre-built formulas for common calculations
   - KPI measures
   - Time intelligence functions

### HTML Dashboard Templates

Generate HTML dashboard templates with:
- Responsive design
- Interactive charts using Plotly.js
- Bootstrap styling
- Mobile-friendly layouts

## 🔧 API Reference

### AgentTask Model
```python
class AgentTask:
    task_id: str              # Unique identifier
    task_type: str            # Type of analysis
    description: str          # Task description
    input_data: Dict          # Input data (file paths, raw data)
    parameters: Dict          # Task-specific parameters
    priority: str            # high, medium, low
```

### AgentResponse Model
```python
class AgentResponse:
    task_id: str             # Task identifier
    agent_type: str          # Agent that processed the task
    status: str              # success, error, partial
    result: Dict             # Analysis results
    insights: List[str]      # Key insights
    recommendations: List[str] # Actionable recommendations
    metadata: Dict           # Additional information
    execution_time: float    # Processing time
    tokens_used: int         # AI tokens consumed
```

## 🛠️ Development

### Adding New Agents

1. **Create agent class** inheriting from `BaseAgent`
2. **Implement required methods:**
   - `get_system_prompt()`
   - `process_task()`
   - `get_capabilities()`

3. **Add agent-specific prompts** in the prompts module
4. **Update UI** to include new agent interface

### Adding New Analysis Types

1. **Define prompts** in appropriate prompts file
2. **Add handler method** in the relevant agent
3. **Update UI** with new task type option
4. **Add parameter configuration** interface

### Custom Prompts

All AI prompts are stored in the `prompts/` directory and can be customized:

- `data_analysis_prompts.py` - Data analysis and dashboard prompts
- `storytelling_prompts.py` - Data storytelling prompts
- `document_prompts.py` - Document generation prompts
- `gap_analysis_prompts.py` - Gap analysis prompts

## 📁 File Formats Supported

### Input Formats
- **CSV**: Comma-separated values
- **Excel**: .xlsx, .xls files
- **JSON**: Structured JSON data
- **Parquet**: Columnar data format (planned)

### Output Formats
- **JSON**: Analysis results and metadata
- **Markdown**: Formatted reports
- **HTML**: Dashboard templates
- **CSV**: Processed data exports

## 🔍 Troubleshooting

### Common Issues

1. **"Azure OpenAI client is not configured"**
   - Check your API key and endpoint
   - Ensure you have access to GPT-4o deployment
   - Verify the endpoint URL format

2. **"File upload failed"**
   - Check file format (CSV, Excel, JSON)
   - Ensure file size is reasonable (<100MB)
   - Verify file is not corrupted

3. **"Analysis failed"**
   - Check data quality and format
   - Ensure sufficient data for analysis type
   - Review error message for specific issues

4. **Poor analysis quality**
   - Provide more business context
   - Check data quality first
   - Ensure appropriate analysis type selection

### Getting Help

1. **Check logs** in the console output
2. **Validate environment** with `python main.py --validate`
3. **Review error messages** in the UI
4. **Check Azure OpenAI service status**

## 🎯 Best Practices

### Data Preparation
- Clean data before analysis
- Ensure consistent data types
- Remove obvious outliers or errors
- Include relevant business context

### Analysis Selection
- Start with data overview for new datasets
- Use data quality assessment before deep analysis
- Choose appropriate analysis type for your objectives
- Provide clear business context

### Results Interpretation
- Review insights carefully for business relevance
- Cross-validate findings with domain knowledge
- Use recommendations as starting points
- Consider multiple analysis types for comprehensive understanding

## 🔮 Roadmap

### Phase 1 (Current)
- ✅ Data Analysis Agent
- ✅ Streamlit UI
- ✅ Azure OpenAI Integration
- ✅ Basic visualization recommendations

### Phase 2 (Coming Soon)
- 🚧 Data Storytelling Agent
- 🚧 Document Generation Agent
- 🚧 Gap Analysis Agent
- 🚧 FastAPI backend

### Phase 3 (Future)
- 📋 Advanced ML model integration
- 📋 Real-time data stream analysis
- 📋 Automated report generation
- 📋 Enterprise SSO integration

## 🤝 Contributing

This is a demonstration system built by MiniMax Agent. For production use, consider:

1. **Security enhancements**
   - Secure credential management
   - User authentication
   - Data encryption

2. **Scalability improvements**
   - Database integration
   - Async processing
   - Load balancing

3. **Additional features**
   - More agent types
   - Advanced visualizations
   - Integration with BI tools

## 📄 License

This project is created by MiniMax Agent as a demonstration of intelligent multi-agent systems for data analysis and documentation.

## 🙏 Acknowledgments

- Azure OpenAI for providing the AI capabilities
- Streamlit for the web interface framework
- Pandas, NumPy, and Scikit-learn for data processing
- Plotly and Matplotlib for visualizations
- The open-source community for various supporting libraries

---

**Built with ❤️ by MiniMax Agent**

*For questions, issues, or suggestions, please refer to the troubleshooting section or check the system logs for detailed error information.*
