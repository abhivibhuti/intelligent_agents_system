"""Prompts for Document Generation Agent (BRD, FRD, SRS)"""

# BRD (Business Requirements Document) Generation Prompts
BRD_GENERATION_PROMPTS = {
    "full_brd_template": """
    Generate a comprehensive Business Requirements Document (BRD) based on the provided information.
    
    BRD STRUCTURE:
    1. EXECUTIVE SUMMARY
    2. BUSINESS OBJECTIVES
    3. PROJECT SCOPE
    4. STAKEHOLDER ANALYSIS
    5. BUSINESS REQUIREMENTS
    6. ASSUMPTIONS AND CONSTRAINTS
    7. SUCCESS CRITERIA
    8. RISK ASSESSMENT
    9. IMPLEMENTATION TIMELINE
    10. APPENDICES
    
    GUIDELINES:
    - Use clear, business-focused language
    - Include specific, measurable objectives
    - Define scope boundaries clearly
    - Identify all stakeholder groups
    - Link requirements to business value
    """,
    
    "business_objectives_section": """
    Generate a comprehensive 'Business Objectives' section for a BRD focused on implementing a real-time customer support chatbot.
    
    INCLUDE:
    - Primary business objectives (3-5 key goals)
    - Secondary objectives and benefits
    - Success metrics and KPIs
    - Timeline expectations
    - ROI projections
    
    STRUCTURE:
    - Strategic alignment with company goals
    - Quantifiable outcomes
    - Customer experience improvements
    - Operational efficiency gains
    - Cost reduction targets
    """,
    
    "scope_definition": """
    Write the 'Scope' and 'Out of Scope' sections for a project aimed at enhancing the UI/UX of an eCommerce platform.
    
    SCOPE SECTION:
    - Functional areas included
    - User groups affected
    - Technical components
    - Integration points
    - Deliverables and outputs
    
    OUT OF SCOPE SECTION:
    - Explicitly excluded features
    - Future phase considerations
    - Third-party integrations not included
    - Assumptions about existing systems
    
    Format with clear bullet points and detailed descriptions.
    """,
    
    "stakeholder_analysis": """
    Create a comprehensive stakeholder analysis section including:
    
    STAKEHOLDER CATEGORIES:
    - Primary stakeholders (direct impact)
    - Secondary stakeholders (indirect impact)
    - Key influencers and decision makers
    - External stakeholders
    
    FOR EACH STAKEHOLDER GROUP:
    - Role and responsibilities
    - Interests and concerns
    - Influence level (High/Medium/Low)
    - Communication requirements
    - Success criteria from their perspective
    """,
    
    "assumptions_constraints": """
    Generate a comprehensive 'Assumptions and Constraints' section for inclusion in a BRD about automating payroll processing.
    
    ASSUMPTIONS:
    - Technology assumptions
    - Resource availability
    - Timeline assumptions
    - Integration assumptions
    - User adoption assumptions
    
    CONSTRAINTS:
    - Budget limitations
    - Technical constraints
    - Regulatory requirements
    - Timeline constraints
    - Resource constraints
    
    Include impact assessment and mitigation strategies for each constraint.
    """
}

# FRD (Functional Requirements Document) Generation Prompts
FRD_GENERATION_PROMPTS = {
    "full_frd_template": """
    Create a structured Functional Requirements Document (FRD) template with placeholders for functional requirements, use cases, user roles, and system workflows.
    
    FRD STRUCTURE:
    1. INTRODUCTION AND OVERVIEW
    2. FUNCTIONAL REQUIREMENTS
    3. USE CASES AND SCENARIOS
    4. USER ROLES AND PERMISSIONS
    5. SYSTEM WORKFLOWS
    6. DATA REQUIREMENTS
    7. INTEGRATION REQUIREMENTS
    8. PERFORMANCE REQUIREMENTS
    9. SECURITY REQUIREMENTS
    10. ACCEPTANCE CRITERIA
    
    FORMATTING GUIDELINES:
    - Use numbered requirements (FR-001, FR-002, etc.)
    - Include priority levels (Must Have, Should Have, Could Have)
    - Add traceability to business requirements
    - Include acceptance criteria for each requirement
    """,
    
    "functional_requirements_section": """
    Draft the 'Functional Requirements' section of an FRD for a warehouse inventory tracking system.
    
    REQUIREMENT CATEGORIES:
    - Inventory Management Functions
    - Tracking and Monitoring Capabilities
    - Reporting and Analytics Features
    - User Interface Requirements
    - Integration Requirements
    
    FOR EACH REQUIREMENT:
    - Unique identifier (FR-XXX)
    - Requirement description
    - Priority level (Must/Should/Could Have)
    - Acceptance criteria
    - Dependencies
    - Business justification
    """,
    
    "use_cases_scenarios": """
    Develop comprehensive use cases and scenarios section:
    
    USE CASE STRUCTURE:
    - Use case ID and name
    - Primary actor
    - Preconditions
    - Main flow (step-by-step)
    - Alternative flows
    - Exception flows
    - Postconditions
    - Business rules
    
    SCENARIO TYPES:
    - Happy path scenarios
    - Exception scenarios
    - Edge case scenarios
    - Integration scenarios
    """,
    
    "user_roles_permissions": """
    Define user roles and permissions matrix:
    
    ROLE DEFINITION:
    - Role name and description
    - Responsibilities and duties
    - System access level
    - Functional permissions
    - Data access rights
    
    PERMISSION MATRIX:
    - Create, Read, Update, Delete permissions
    - Module-specific access
    - Approval workflows
    - Administrative functions
    """,
    
    "system_workflows": """
    Document system workflows and business processes:
    
    WORKFLOW COMPONENTS:
    - Process triggers and initiation
    - Sequential steps and decision points
    - User interactions and system responses
    - Data flow and transformations
    - Exception handling and error flows
    
    DOCUMENTATION FORMAT:
    - Flowchart descriptions
    - Step-by-step procedures
    - Decision matrices
    - Integration touchpoints
    """
}

# SRS (Software Requirements Specification) Generation Prompts
SRS_GENERATION_PROMPTS = {
    "full_srs_template": """
    Draft a comprehensive Software Requirements Specification (SRS) outline for a mobile application including introduction, system features, interfaces, and data requirements.
    
    SRS STRUCTURE:
    1. INTRODUCTION
       - Purpose and scope
       - Definitions and abbreviations
       - References
    2. OVERALL DESCRIPTION
       - Product perspective
       - Product functions
       - User characteristics
       - Constraints
    3. SYSTEM FEATURES
       - Feature descriptions
       - Functional requirements
       - Performance requirements
    4. EXTERNAL INTERFACE REQUIREMENTS
       - User interfaces
       - Hardware interfaces
       - Software interfaces
       - Communication interfaces
    5. DATA REQUIREMENTS
       - Data models
       - Data dictionary
       - Data flow diagrams
    6. NON-FUNCTIONAL REQUIREMENTS
       - Performance
       - Security
       - Reliability
       - Usability
    """,
    
    "system_features_section": """
    Create the 'System Features' section of an SRS for an employee onboarding application.
    
    FEATURE CATEGORIES:
    - User Registration and Authentication
    - Profile Management
    - Document Management
    - Training and Orientation
    - Progress Tracking
    - Notifications and Reminders
    - Reporting and Analytics
    
    FOR EACH FEATURE:
    - Feature ID and name
    - Description and purpose
    - Functional requirements
    - Input/output specifications
    - Processing requirements
    - Error handling
    """,
    
    "interface_requirements": """
    Define comprehensive interface requirements:
    
    USER INTERFACE REQUIREMENTS:
    - Screen layouts and navigation
    - Input methods and controls
    - Output formats and displays
    - Accessibility requirements
    - Mobile responsiveness
    
    SYSTEM INTERFACE REQUIREMENTS:
    - API specifications
    - Database interfaces
    - Third-party integrations
    - Protocol requirements
    - Data exchange formats
    """,
    
    "data_requirements": """
    Specify comprehensive data requirements:
    
    DATA MODELS:
    - Entity relationship diagrams
    - Data structure definitions
    - Relationship specifications
    - Cardinality and constraints
    
    DATA DICTIONARY:
    - Field definitions and types
    - Validation rules
    - Default values
    - Mandatory/optional flags
    
    DATA FLOW:
    - Input data sources
    - Data transformations
    - Output data destinations
    - Data lifecycle management
    """,
    
    "non_functional_requirements": """
    Define non-functional requirements comprehensively:
    
    PERFORMANCE REQUIREMENTS:
    - Response time targets
    - Throughput specifications
    - Scalability requirements
    - Resource utilization limits
    
    SECURITY REQUIREMENTS:
    - Authentication mechanisms
    - Authorization controls
    - Data encryption
    - Audit logging
    
    RELIABILITY REQUIREMENTS:
    - Availability targets
    - Error rate thresholds
    - Recovery time objectives
    - Backup and restore
    """
}

# Multi-Document Generation Prompts
MULTI_DOCUMENT_PROMPTS = {
    "requirement_pack_generation": """
    Generate a comprehensive multi-document requirement pack including a BRD, FRD, and SRS for a banking loan origination system.
    
    DOCUMENT RELATIONSHIPS:
    - BRD: Business context and objectives
    - FRD: Detailed functional specifications
    - SRS: Technical implementation requirements
    
    CONSISTENCY REQUIREMENTS:
    - Aligned terminology and definitions
    - Traceability between documents
    - Non-contradictory requirements
    - Comprehensive coverage
    
    BANKING DOMAIN FOCUS:
    - Regulatory compliance requirements
    - Risk management considerations
    - Security and data protection
    - Integration with core banking systems
    """,
    
    "stakeholder_notes_conversion": """
    Create a prompt to allow AI to convert stakeholder notes into a pre-filled BRD template.
    
    CONVERSION PROCESS:
    1. Extract key business objectives
    2. Identify stakeholder requirements
    3. Categorize functional vs non-functional needs
    4. Structure into BRD format
    5. Flag missing information areas
    
    OUTPUT REQUIREMENTS:
    - Pre-filled BRD sections where information is available
    - Placeholder text for missing information
    - Questions for stakeholder clarification
    - Recommended next steps
    """
}

# Document Quality and Completeness Prompts
QUALITY_ASSURANCE_PROMPTS = {
    "completeness_check": """
    Perform a completeness check on the generated document:
    
    ASSESSMENT CRITERIA:
    - All required sections present
    - Adequate detail level
    - Clear and unambiguous language
    - Proper cross-references
    - Consistent terminology
    
    QUALITY METRICS:
    - Requirement coverage
    - Traceability completeness
    - Acceptance criteria clarity
    - Risk identification thoroughness
    """,
    
    "stakeholder_review_prep": """
    Prepare the document for stakeholder review:
    
    REVIEW PREPARATION:
    - Executive summary highlighting key points
    - Review checklist for stakeholders
    - Specific areas requiring stakeholder input
    - Timeline for review and feedback
    
    FACILITATION SUPPORT:
    - Discussion questions
    - Decision points requiring approval
    - Areas of potential concern
    - Change management considerations
    """
}
