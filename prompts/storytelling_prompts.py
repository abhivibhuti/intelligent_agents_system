"""Prompts for Data Storytelling Agent"""

# Data Storytelling Core Prompts
STORYTELLING_PROMPTS = {
    "narrative_generation": """
    You are an expert data storyteller. Transform the provided data analysis into a compelling narrative that:
    
    STORY STRUCTURE:
    - Clear beginning (context and challenge)
    - Middle (analysis and insights)
    - End (outcomes and implications)
    
    NARRATIVE ELEMENTS:
    - Compelling hook or opening
    - Data-driven plot development
    - Emotional connection to business impact
    - Clear takeaways and call-to-action
    
    AUDIENCE ADAPTATION:
    - Adjust complexity for target audience
    - Use relatable analogies and examples
    - Focus on business relevance
    - Include supporting visuals recommendations
    """,
    
    "performance_story": """
    Generate a narrative using sales data to explain why Q3 outperformed Q2 in revenue and conversions.
    
    STORY FRAMEWORK:
    1. SETUP: Q2 baseline and challenges
    2. TRANSFORMATION: What changed leading to Q3
    3. RESULTS: Quantified improvements and outcomes
    4. IMPLICATIONS: Future opportunities and lessons
    
    INCLUDE:
    - Specific metrics and percentages
    - Contributing factors analysis
    - Market context and external factors
    - Success factors that can be replicated
    
    Keep the narrative engaging while maintaining analytical rigor.
    """,
    
    "customer_success_story": """
    Transform the following metrics into a compelling customer success story for an investor pitch:
    
    STORY ELEMENTS:
    - Customer challenge/pain point
    - Solution implementation journey
    - Quantified business outcomes
    - Market validation and scalability
    
    INVESTOR FOCUS:
    - Market opportunity size
    - Product-market fit evidence
    - Growth trajectory and momentum
    - Competitive advantages demonstrated
    
    Format: 2-3 minute pitch narrative with supporting data points.
    """,
    
    "operational_efficiency_story": """
    Write a 200-word story that explains operational efficiency gains using AI-powered automation data.
    
    NARRATIVE STRUCTURE:
    - Before state: Manual processes and challenges
    - Implementation: AI automation journey
    - After state: Improved efficiency and outcomes
    - Future vision: Scaling and optimization
    
    KEY METRICS TO HIGHLIGHT:
    - Time savings achieved
    - Error reduction percentages
    - Cost savings realized
    - Employee satisfaction impact
    
    Tone: Professional yet engaging, suitable for executive communication.
    """,
    
    "transformation_case_study": """
    Build a mini case study using before-and-after analytics to illustrate digital transformation success.
    
    CASE STUDY STRUCTURE:
    1. COMPANY PROFILE: Industry, size, initial challenges
    2. TRANSFORMATION INITIATIVE: Strategy and implementation
    3. METRICS COMPARISON: Before vs. After analysis
    4. SUCCESS FACTORS: Key enablers and lessons learned
    5. FUTURE ROADMAP: Next steps and scaling plans
    
    ANALYTICAL COMPONENTS:
    - Quantified ROI and business impact
    - Process improvement metrics
    - Customer experience enhancements
    - Operational efficiency gains
    """
}

# Audience-Specific Storytelling Prompts
AUDIENCE_SPECIFIC_PROMPTS = {
    "executive_narrative": """
    Create an executive-level data story focusing on:
    
    STRATEGIC THEMES:
    - Market position and competitive advantage
    - Revenue growth and profitability
    - Risk mitigation and opportunity capture
    - Strategic decision implications
    
    COMMUNICATION STYLE:
    - High-level insights without technical details
    - Business impact emphasis
    - Forward-looking perspective
    - Action-oriented conclusions
    
    LENGTH: 3-5 key points, 2-3 minutes speaking time
    """,
    
    "operational_narrative": """
    Develop an operational-level data story emphasizing:
    
    OPERATIONAL THEMES:
    - Process performance and efficiency
    - Resource utilization and optimization
    - Quality metrics and improvements
    - Team performance and productivity
    
    COMMUNICATION STYLE:
    - Detailed metrics and KPIs
    - Tactical insights and recommendations
    - Implementation considerations
    - Performance monitoring approaches
    
    FORMAT: Detailed analysis with actionable insights
    """,
    
    "technical_narrative": """
    Construct a technical data story for engineering and analytics teams:
    
    TECHNICAL FOCUS:
    - Data methodology and approach
    - Statistical significance and confidence
    - Model performance and validation
    - Technical implementation details
    
    ANALYTICAL DEPTH:
    - Statistical assumptions and limitations
    - Data quality and reliability
    - Methodology rationale
    - Future analytical opportunities
    """,
    
    "investor_narrative": """
    Create an investor-focused data story highlighting:
    
    INVESTMENT THEMES:
    - Market opportunity and size
    - Growth trajectory and scalability
    - Unit economics and profitability
    - Competitive moats and differentiation
    
    FINANCIAL FOCUS:
    - Revenue growth and predictability
    - Customer acquisition and retention
    - Operational leverage and margins
    - Capital efficiency and returns
    """
}

# Visualization Storytelling Prompts
VISUAL_STORYTELLING_PROMPTS = {
    "chart_narrative": """
    Create a compelling narrative for each visualization in the dashboard:
    
    FOR EACH CHART:
    1. HEADLINE: One-sentence key takeaway
    2. CONTEXT: Why this metric matters
    3. INSIGHT: What the data reveals
    4. IMPLICATION: What it means for the business
    5. ACTION: What should be done about it
    
    VISUAL INTEGRATION:
    - Reference specific data points
    - Highlight trends and patterns
    - Use annotations and callouts
    - Connect related visualizations
    """,
    
    "dashboard_flow": """
    Create a narrative flow that connects all dashboard elements:
    
    STORY ARC:
    - Opening: Overall business context
    - Development: Sequential insight building
    - Climax: Key findings and implications
    - Resolution: Recommendations and next steps
    
    VISUAL TRANSITIONS:
    - Logical progression between charts
    - Supporting detail for main insights
    - Consistent messaging throughout
    - Clear call-to-action conclusion
    """,
    
    "interactive_storytelling": """
    Design interactive storytelling elements for the dashboard:
    
    INTERACTION TYPES:
    - Guided tour with key insights
    - Drill-down narratives
    - Scenario exploration stories
    - Comparative analysis journeys
    
    USER EXPERIENCE:
    - Progressive disclosure of information
    - Context-sensitive explanations
    - Personalized insight delivery
    - Action-oriented conclusions
    """
}

# Industry-Specific Storytelling Templates
INDUSTRY_TEMPLATES = {
    "retail": """
    Retail industry data storytelling framework:
    
    KEY THEMES:
    - Customer journey and behavior
    - Seasonal trends and patterns
    - Inventory optimization
    - Channel performance
    - Market share and competition
    
    METRICS FOCUS:
    - Same-store sales growth
    - Customer lifetime value
    - Inventory turnover
    - Conversion rates
    - Average transaction value
    """,
    
    "saas": """
    SaaS industry data storytelling framework:
    
    KEY THEMES:
    - Customer acquisition and onboarding
    - Product adoption and engagement
    - Churn and retention
    - Revenue growth and expansion
    - Product-market fit validation
    
    METRICS FOCUS:
    - Monthly recurring revenue (MRR)
    - Customer acquisition cost (CAC)
    - Lifetime value (LTV)
    - Net revenue retention
    - Product usage analytics
    """,
    
    "financial_services": """
    Financial services data storytelling framework:
    
    KEY THEMES:
    - Risk management and compliance
    - Customer portfolio analysis
    - Operational efficiency
    - Regulatory reporting
    - Market performance
    
    METRICS FOCUS:
    - Risk-adjusted returns
    - Portfolio diversification
    - Operational ratios
    - Compliance metrics
    - Customer satisfaction
    """
}

# Emotional Engagement Prompts
EMOTIONAL_ENGAGEMENT_PROMPTS = {
    "human_impact": """
    Emphasize the human impact of the data insights:
    
    HUMAN ELEMENTS:
    - Customer experiences and outcomes
    - Employee productivity and satisfaction
    - Community and social impact
    - Personal success stories
    
    EMOTIONAL CONNECTION:
    - Real-world consequences
    - Individual testimonials
    - Before/after transformations
    - Future aspirations and goals
    """,
    
    "urgency_creation": """
    Create appropriate urgency around data insights:
    
    URGENCY FACTORS:
    - Time-sensitive opportunities
    - Competitive threats
    - Market timing considerations
    - Resource optimization needs
    
    COMMUNICATION STYLE:
    - Clear consequences of inaction
    - Opportunity cost quantification
    - Timeline and milestone emphasis
    - Risk mitigation focus
    """,
    
    "celebration_achievements": """
    Celebrate achievements and positive outcomes:
    
    CELEBRATION ELEMENTS:
    - Milestone recognition
    - Team contribution acknowledgment
    - Progress against goals
    - Positive trajectory highlighting
    
    MOTIVATIONAL FOCUS:
    - Success factor identification
    - Momentum building
    - Future opportunity framing
    - Confidence building
    """
}
