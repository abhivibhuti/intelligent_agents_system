"""Configuration settings for the Intelligent Agents System"""

import os
from typing import Dict, Any
from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    """Application settings using Pydantic BaseSettings"""
    
    # Azure OpenAI Configuration
    azure_openai_api_key: str = Field(default="", description="Azure OpenAI API Key")
    azure_openai_endpoint: str = Field(default="", description="Azure OpenAI Endpoint")
    azure_openai_api_version: str = Field(default="2024-02-01", description="Azure OpenAI API Version")
    azure_openai_deployment_name: str = Field(default="gpt-4o", description="Azure OpenAI Deployment Name")
    
    # Application Configuration
    app_title: str = Field(default="Intelligent Multi-Agent System", description="Application Title")
    app_description: str = Field(default="Data Analysis, Visualization, and Documentation System", description="Application Description")
    upload_max_size: int = Field(default=100, description="Maximum upload size in MB")
    
    # File Paths
    uploads_dir: str = Field(default="uploads", description="Directory for uploaded files")
    outputs_dir: str = Field(default="outputs", description="Directory for output files")
    templates_dir: str = Field(default="templates", description="Directory for document templates")
    
    # Model Configuration
    temperature: float = Field(default=0.1, description="Model temperature for consistency")
    max_tokens: int = Field(default=4000, description="Maximum tokens per response")
    
    class Config:
        env_file = ".env"
        env_prefix = "IAS_"

# Global settings instance
settings = Settings()

# Model configurations for different agents
AGENT_CONFIGS = {
    "data_analysis": {
        "model": "gpt-4o",
        "temperature": 0.1,
        "max_tokens": 4000,
        "description": "Specialized in data analysis and statistical insights"
    },
    "data_storytelling": {
        "model": "gpt-4o",
        "temperature": 0.3,
        "max_tokens": 3000,
        "description": "Specialized in creating compelling data narratives"
    },
    "document_generation": {
        "model": "gpt-4o",
        "temperature": 0.1,
        "max_tokens": 5000,
        "description": "Specialized in generating BRD, FRD, and SRS documents"
    },
    "gap_analysis": {
        "model": "gpt-4o",
        "temperature": 0.1,
        "max_tokens": 3000,
        "description": "Specialized in identifying requirement gaps and inconsistencies"
    }
}

# Visualization configurations
VIZUALIZATION_CONFIG = {
    "matplotlib": {
        "backend": "Agg",
        "font_family": ["Noto Sans CJK SC", "WenQuanYi Zen Hei", "PingFang SC", "Arial Unicode MS", "Hiragino Sans GB"],
        "unicode_minus": False
    },
    "plotly": {
        "theme": "plotly_white",
        "color_palette": ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]
    }
}

# Dashboard templates
DASHBOARD_TEMPLATES = {
    "powerbi": {
        "executive": "executive_dashboard_template.pbix",
        "operational": "operational_dashboard_template.pbix",
        "analytical": "analytical_dashboard_template.pbix"
    },
    "html": {
        "executive": "executive_dashboard.html",
        "operational": "operational_dashboard.html",
        "analytical": "analytical_dashboard.html"
    }
}
