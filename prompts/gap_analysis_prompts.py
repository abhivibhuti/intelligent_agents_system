"""Prompts for Gap Analysis Agent"""

# Requirement Gap Analysis Prompts
GAP_ANALYSIS_PROMPTS = {
    "requirement_gap_identification": """
    Identify requirement gaps between the current BRD and the project charter for a logistics management project.
    
    ANALYSIS FRAMEWORK:
    1. SCOPE ALIGNMENT:
       - Compare project charter scope vs BRD scope
       - Identify scope creep or reduction
       - Assess boundary definition consistency
    
    2. OBJECTIVE MATCHING:
       - Business objectives alignment
       - Success criteria consistency
       - Timeline and milestone alignment
    
    3. STAKEHOLDER COVERAGE:
       - Stakeholder identification completeness
       - Role and responsibility alignment
       - Communication plan consistency
    
    4. DELIVERABLE MAPPING:
       - Expected vs documented deliverables
       - Quality standards alignment
       - Acceptance criteria consistency
    
    OUTPUT FORMAT:
    - Gap identification with specific references
    - Impact assessment (High/Medium/Low)
    - Recommended resolution actions
    - Timeline implications
    """,
    
    "frs_integration_gaps": """
    Analyze a given Functional Requirements Specification (FRS) and highlight missing system integration details using AI.
    
    INTEGRATION ANALYSIS AREAS:
    1. SYSTEM INTERFACES:
       - API specifications completeness
       - Data exchange format definitions
       - Communication protocol details
       - Error handling mechanisms
    
    2. DATA INTEGRATION:
       - Data mapping specifications
       - Transformation rules
       - Data validation requirements
       - Synchronization mechanisms
    
    3. SECURITY INTEGRATION:
       - Authentication mechanisms
       - Authorization protocols
       - Data encryption requirements
       - Audit trail specifications
    
    4. PERFORMANCE INTEGRATION:
       - Load balancing requirements
       - Scalability considerations
       - Response time specifications
       - Resource utilization limits
    
    ASSESSMENT OUTPUT:
    - Missing integration details by category
    - Risk level of each gap
    - Recommended specification additions
    - Implementation complexity impact
    """,
    
    "brd_development_gaps": """
    Create a comprehensive checklist of typical BRD gaps that can delay development or QA sign-off.
    
    COMMON GAP CATEGORIES:
    
    1. BUSINESS REQUIREMENTS GAPS:
       - Vague or unmeasurable objectives
       - Missing success criteria
       - Incomplete stakeholder identification
       - Unclear business rules
       - Missing compliance requirements
    
    2. FUNCTIONAL SPECIFICATION GAPS:
       - Incomplete use case coverage
       - Missing exception handling scenarios
       - Unclear user role definitions
       - Incomplete workflow specifications
       - Missing integration requirements
    
    3. NON-FUNCTIONAL REQUIREMENT GAPS:
       - Performance criteria not specified
       - Security requirements incomplete
       - Usability standards missing
       - Scalability requirements undefined
       - Availability targets not set
    
    4. PROJECT MANAGEMENT GAPS:
       - Timeline dependencies unclear
       - Resource allocation incomplete
       - Risk assessment insufficient
       - Change management process undefined
       - Communication plan missing
    
    CHECKLIST FORMAT:
    - Yes/No assessment items
    - Criticality rating (Critical/Important/Nice to Have)
    - Potential delay impact (Days/Weeks/Months)
    - Recommended resolution approach
    """,
    
    "srs_stakeholder_gaps": """
    Generate a side-by-side comparison showing coverage gaps between the SRS and stakeholder expectations.
    
    COMPARISON FRAMEWORK:
    
    1. FUNCTIONAL COVERAGE:
       - Stakeholder expected features vs SRS documented features
       - Use case coverage analysis
       - Business process mapping completeness
    
    2. PERFORMANCE EXPECTATIONS:
       - Expected vs specified performance metrics
       - Scalability requirement alignment
       - User experience expectations
    
    3. INTEGRATION REQUIREMENTS:
       - Expected system integrations
       - Data sharing requirements
       - Third-party service expectations
    
    4. OPERATIONAL CONSIDERATIONS:
       - Support and maintenance expectations
       - Training and documentation needs
       - Deployment and rollout requirements
    
    OUTPUT FORMAT:
    | Stakeholder Expectation | SRS Coverage | Gap Status | Priority | Resolution Needed |
    |-------------------------|--------------|------------|----------|-------------------|
    | [Expectation]           | [Coverage]   | [Gap/OK]   | [H/M/L]  | [Action Required] |
    
    Include summary of critical gaps and recommended next steps.
    """,
    
    "peer_review_gaps": """
    Write a stakeholder-ready briefing highlighting 3 key requirement gaps discovered during peer review.
    
    BRIEFING STRUCTURE:
    
    1. EXECUTIVE SUMMARY:
       - Overview of review process
       - Key findings summary
       - Recommended actions
    
    2. GAP ANALYSIS DETAILS:
       For each of the 3 key gaps:
       - Gap description and context
       - Business impact assessment
       - Risk implications
       - Proposed resolution
       - Timeline and resource requirements
    
    3. PRIORITIZATION MATRIX:
       - Gap priority ranking
       - Implementation urgency
       - Resource allocation needs
       - Dependencies and constraints
    
    4. NEXT STEPS:
       - Immediate actions required
       - Responsible parties
       - Decision points
       - Review and approval process
    
    COMMUNICATION GUIDELINES:
    - Use business language, avoid technical jargon
    - Focus on impact and solutions
    - Include specific timelines
    - Provide clear recommendations
    """
}

# Cross-Document Analysis Prompts
CROSS_DOCUMENT_ANALYSIS_PROMPTS = {
    "document_consistency_check": """
    Perform a comprehensive consistency check across BRD, FRD, and SRS documents.
    
    CONSISTENCY ANALYSIS AREAS:
    
    1. TERMINOLOGY ALIGNMENT:
       - Business terms consistency
       - Technical terminology alignment
       - Acronym and abbreviation usage
       - Definition consistency across documents
    
    2. REQUIREMENT TRACEABILITY:
       - Business requirements to functional requirements mapping
       - Functional requirements to system requirements mapping
       - Acceptance criteria alignment
       - Success metrics consistency
    
    3. SCOPE BOUNDARY CONSISTENCY:
       - In-scope/out-of-scope alignment
       - Feature coverage consistency
       - Integration boundary definitions
       - Assumption alignment
    
    4. STAKEHOLDER ROLE CONSISTENCY:
       - Role definitions across documents
       - Responsibility allocation
       - Decision-making authority
       - Communication requirements
    
    OUTPUT REQUIREMENTS:
    - Inconsistency identification with document references
    - Severity assessment (Critical/Major/Minor)
    - Recommended resolution approach
    - Impact on project timeline and scope
    """,
    
    "version_control_gaps": """
    Identify gaps in version control and change management across requirement documents.
    
    VERSION CONTROL ANALYSIS:
    
    1. DOCUMENT VERSION ALIGNMENT:
       - Version number consistency
       - Change history completeness
       - Approval status tracking
       - Distribution control
    
    2. CHANGE IMPACT ASSESSMENT:
       - Cross-document change impact
       - Requirement dependency tracking
       - Stakeholder notification requirements
       - Approval workflow compliance
    
    3. BASELINE MANAGEMENT:
       - Baseline establishment criteria
       - Change control procedures
       - Impact assessment processes
       - Rollback procedures
    
    GAP IDENTIFICATION:
    - Missing version control elements
    - Inconsistent change procedures
    - Incomplete impact assessments
    - Inadequate approval tracking
    """
}

# Quality Assurance Gap Analysis Prompts
QUALITY_ASSURANCE_GAPS_PROMPTS = {
    "acceptance_criteria_gaps": """
    Analyze acceptance criteria completeness and quality across all requirement documents.
    
    ACCEPTANCE CRITERIA ANALYSIS:
    
    1. COMPLETENESS ASSESSMENT:
       - All requirements have acceptance criteria
       - Criteria cover all functional aspects
       - Non-functional requirements included
       - Edge cases and exceptions covered
    
    2. QUALITY EVALUATION:
       - Criteria are specific and measurable
       - Pass/fail determination is clear
       - Test scenarios are implied
       - Business value is evident
    
    3. TESTABILITY ASSESSMENT:
       - Criteria can be objectively tested
       - Required test data is identifiable
       - Test environment needs are clear
       - Automation potential is considered
    
    GAP REPORTING:
    - Missing acceptance criteria
    - Vague or ambiguous criteria
    - Untestable requirements
    - Incomplete coverage areas
    """,
    
    "risk_assessment_gaps": """
    Evaluate risk assessment completeness in requirement documents.
    
    RISK ANALYSIS FRAMEWORK:
    
    1. BUSINESS RISK COVERAGE:
       - Market and competitive risks
       - Operational impact risks
       - Financial and budget risks
       - Regulatory compliance risks
    
    2. TECHNICAL RISK COVERAGE:
       - Implementation complexity risks
       - Integration and compatibility risks
       - Performance and scalability risks
       - Security and data protection risks
    
    3. PROJECT RISK COVERAGE:
       - Timeline and schedule risks
       - Resource availability risks
       - Stakeholder alignment risks
       - Change management risks
    
    RISK ASSESSMENT QUALITY:
    - Risk probability assessment
    - Impact evaluation completeness
    - Mitigation strategy definition
    - Contingency planning adequacy
    
    GAP IDENTIFICATION:
    - Missing risk categories
    - Incomplete risk assessments
    - Inadequate mitigation plans
    - Insufficient monitoring procedures
    """
}

# Compliance and Standards Gap Analysis
COMPLIANCE_GAP_ANALYSIS_PROMPTS = {
    "regulatory_compliance_gaps": """
    Assess regulatory compliance requirement coverage gaps.
    
    COMPLIANCE ANALYSIS AREAS:
    
    1. INDUSTRY REGULATIONS:
       - Sector-specific requirements (GDPR, HIPAA, SOX, etc.)
       - Data protection and privacy laws
       - Financial reporting requirements
       - Safety and security standards
    
    2. INTERNAL POLICY COMPLIANCE:
       - Corporate governance requirements
       - Information security policies
       - Data management standards
       - Audit and reporting procedures
    
    3. INTERNATIONAL STANDARDS:
       - ISO standards compliance
       - Quality management requirements
       - Environmental standards
       - Accessibility requirements
    
    GAP ASSESSMENT:
    - Missing compliance requirements
    - Incomplete compliance specifications
    - Unclear compliance validation methods
    - Insufficient compliance monitoring
    """,
    
    "standards_alignment_gaps": """
    Evaluate alignment with industry best practices and standards.
    
    STANDARDS EVALUATION:
    
    1. DOCUMENTATION STANDARDS:
       - Template compliance
       - Content completeness standards
       - Quality criteria alignment
       - Review process standards
    
    2. PROCESS STANDARDS:
       - Requirements engineering best practices
       - Change management standards
       - Quality assurance processes
       - Project management methodologies
    
    3. TECHNICAL STANDARDS:
       - Architecture standards
       - Development methodologies
       - Testing standards
       - Deployment practices
    
    ALIGNMENT ASSESSMENT:
    - Standards compliance level
    - Best practice adoption gaps
    - Process improvement opportunities
    - Quality enhancement recommendations
    """
}
