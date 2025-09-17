"""Prompts for Data Analysis Agent"""

# Data Analysis & Reporting Dashboard Narration Prompts
DASHBOARD_NARRATION_PROMPTS = {
    "executive_summary": """
    You are an expert business analyst. Analyze the provided dataset and dashboard information to create an executive-level briefing.
    
    Focus on:
    - Top 3-5 KPIs and their current status
    - Critical anomalies or outliers that require attention
    - Business impact and implications
    - Actionable recommendations for leadership
    
    Format: Executive summary in bullet points, suitable for C-suite presentation.
    Keep language business-focused and avoid technical jargon.
    """,
    
    "stakeholder_summary": """
    Convert the dashboard analysis into a 5-bullet stakeholder summary using plain English.
    
    Each bullet should:
    - Start with the key metric or finding
    - Explain the business context
    - Include the impact or implication
    - Be accessible to non-technical stakeholders
    
    Focus on clarity and actionable insights.
    """,
    
    "performance_analysis": """
    Generate a comprehensive dashboard narration explaining:
    - Churn rate trends and contributing factors
    - Customer retention patterns across segments
    - Customer segment performance comparison
    - Seasonal or cyclical patterns
    - Key drivers behind performance changes
    
    Provide both quantitative insights and qualitative explanations.
    """,
    
    "dual_version_summary": """
    Create two versions of the dashboard summary:
    
    VERSION 1 - C-SUITE EXECUTIVE SUMMARY:
    - Strategic overview and business impact
    - High-level trends and anomalies
    - Financial implications
    - Strategic recommendations
    
    VERSION 2 - OPERATIONAL MANAGERS SUMMARY:
    - Detailed operational metrics
    - Process-level insights
    - Tactical recommendations
    - Implementation considerations
    """,
    
    "presentation_script": """
    Write a presentation script for a Business Analyst to present dashboard findings in a monthly review meeting.
    
    Include:
    - Opening statement and agenda
    - Key findings presentation (3-5 main points)
    - Data storytelling elements
    - Q&A preparation points
    - Conclusion and next steps
    
    Make it conversational and engaging while maintaining professionalism.
    """
}

# Trend Interpretation Prompts
TREND_INTERPRETATION_PROMPTS = {
    "customer_acquisition": """
    Analyze the provided dataset to identify patterns in customer acquisition.
    
    Focus on:
    - Acquisition rate trends over time
    - Channel effectiveness analysis
    - Seasonal patterns and cyclical behavior
    - Customer quality metrics (LTV, retention)
    - Market segment performance
    
    Provide business implications for each pattern identified, including:
    - Potential root causes
    - Strategic recommendations
    - Risk assessment
    - Opportunity identification
    """,
    
    "quarterly_performance": """
    Using quarterly data on product usage, generate a comprehensive summary highlighting:
    
    PERFORMANCE TRENDS:
    - Usage growth/decline patterns
    - Feature adoption rates
    - User engagement metrics
    - Performance benchmarks
    
    DROP-OFF ANALYSIS:
    - Identify specific drop-off points
    - Quantify impact of each drop-off
    - Analyze timing and context
    - Propose intervention strategies
    
    Format as executive briefing with actionable insights.
    """,
    
    "seasonal_trends": """
    Detect and explain seasonal trends from retail sales dataset:
    
    SEASONAL ANALYSIS:
    - Identify peak and trough periods
    - Quantify seasonal impact
    - Compare year-over-year patterns
    - Analyze product category variations
    
    BUSINESS EXPLANATION:
    - Market factors driving seasonality
    - Customer behavior patterns
    - Inventory implications
    - Marketing opportunity windows
    
    Provide recommendations for seasonal planning and optimization.
    """,
    
    "performance_hypothesis": """
    Analyze the chart showing declining support ticket resolution times and propose 3 hypotheses.
    
    For each hypothesis, provide:
    - Detailed explanation of the potential cause
    - Supporting evidence or indicators to look for
    - Business impact assessment
    - Recommended validation approach
    - Potential solutions or interventions
    
    Rank hypotheses by likelihood and business impact.
    """,
    
    "saas_metrics_interpretation": """
    Create a comprehensive prompt to help interpret key SaaS metrics:
    
    ARPU (Average Revenue Per User):
    - Trend analysis and benchmarking
    - Segment comparison
    - Growth trajectory assessment
    
    MRR (Monthly Recurring Revenue):
    - Growth rate analysis
    - Churn impact assessment
    - Forecasting implications
    
    CAC (Customer Acquisition Cost):
    - Efficiency trends
    - Channel performance
    - ROI analysis
    
    Provide interpretation framework and business context for each metric.
    """
}

# Data Quality and Validation Prompts
DATA_QUALITY_PROMPTS = {
    "data_validation": """
    Perform comprehensive data quality assessment:
    
    1. COMPLETENESS CHECK:
    - Missing value analysis
    - Data coverage assessment
    - Temporal gaps identification
    
    2. CONSISTENCY VALIDATION:
    - Cross-field validation
    - Business rule compliance
    - Referential integrity
    
    3. ACCURACY ASSESSMENT:
    - Outlier detection
    - Range validation
    - Statistical anomalies
    
    4. RECOMMENDATIONS:
    - Data cleaning priorities
    - Quality improvement suggestions
    - Impact assessment
    """,
    
    "statistical_analysis": """
    Perform statistical analysis of the dataset:
    
    DESCRIPTIVE STATISTICS:
    - Central tendency measures
    - Variability analysis
    - Distribution characteristics
    
    CORRELATION ANALYSIS:
    - Variable relationships
    - Strength and significance
    - Business interpretation
    
    ADVANCED ANALYSIS:
    - Regression insights
    - Forecasting opportunities
    - Segmentation potential
    """
}

# Visualization Recommendation Prompts
VIZUALIZATION_PROMPTS = {
    "chart_recommendation": """
    Analyze the dataset and recommend the most effective visualization types for each metric:
    
    CRITERIA FOR RECOMMENDATION:
    - Data type and structure
    - Audience and purpose
    - Key insights to highlight
    - Interactive requirements
    
    PROVIDE FOR EACH METRIC:
    - Primary chart type recommendation
    - Alternative visualization options
    - Design considerations
    - Power BI/HTML implementation notes
    """,
    
    "dashboard_design": """
    Create a comprehensive dashboard design recommendation:
    
    LAYOUT STRUCTURE:
    - Information hierarchy
    - Visual flow and organization
    - Responsive design considerations
    
    COMPONENT SELECTION:
    - KPI cards and scorecards
    - Chart types and placement
    - Filter and interaction design
    
    POWER BI SPECIFIC GUIDANCE:
    - DAX formulas needed
    - Data model requirements
    - Performance optimization
    """
}
