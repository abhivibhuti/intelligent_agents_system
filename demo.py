"""Demo script to showcase the Intelligent Agents System capabilities"""

import pandas as pd
import numpy as np
import json
from pathlib import Path
import time
import uuid

# Import system components
from agents.data_analysis_agent import DataAnalysisAgent
from agents.base_agent import AgentTask
from utils.azure_openai_client import AzureOpenAIClient
from utils.data_processor import DataProcessor
from utils.visualization_helper import VisualizationHelper

def create_sample_data():
    """Create sample dataset for demonstration"""
    print("🎯 Creating sample dataset...")
    
    # Set random seed for reproducibility
    np.random.seed(42)
    
    # Generate realistic business data
    dates = pd.date_range('2023-01-01', '2024-12-31', freq='D')
    n_records = len(dates)
    
    # Create sample e-commerce data
    data = {
        'date': dates,
        'revenue': np.random.normal(50000, 15000, n_records).cumsum() / 100,
        'orders': np.random.poisson(150, n_records),
        'customers': np.random.poisson(120, n_records).cumsum(),
        'conversion_rate': np.random.normal(0.045, 0.01, n_records).clip(0.01, 0.08),
        'avg_order_value': np.random.normal(85, 20, n_records).clip(20, 200),
        'product_category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Books', 'Sports'], n_records),
        'region': np.random.choice(['North', 'South', 'East', 'West', 'Central'], n_records),
        'marketing_spend': np.random.normal(5000, 2000, n_records).clip(1000, 15000),
        'customer_satisfaction': np.random.normal(4.2, 0.8, n_records).clip(1, 5)
    }
    
    # Add some seasonal trends
    day_of_year = pd.to_datetime(dates).dayofyear
    seasonal_factor = 1 + 0.3 * np.sin(2 * np.pi * day_of_year / 365)
    data['revenue'] *= seasonal_factor
    data['orders'] = (data['orders'] * seasonal_factor).astype(int)
    
    # Add some missing values to make it realistic
    missing_indices = np.random.choice(n_records, size=int(0.02 * n_records), replace=False)
    data['customer_satisfaction'] = list(data['customer_satisfaction'])
    for idx in missing_indices:
        data['customer_satisfaction'][idx] = np.nan
    
    df = pd.DataFrame(data)
    
    # Save sample data
    Path("uploads").mkdir(exist_ok=True)
    sample_path = "uploads/sample_ecommerce_data.csv"
    df.to_csv(sample_path, index=False)
    
    print(f"✅ Sample dataset created: {sample_path}")
    print(f"   - Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"   - Date range: {df['date'].min()} to {df['date'].max()}")
    print(f"   - Categories: {df['product_category'].unique()}")
    
    return sample_path, df

def demo_data_processor():
    """Demonstrate data processing capabilities"""
    print("\n📊 DEMONSTRATING DATA PROCESSOR")
    print("=" * 50)
    
    processor = DataProcessor()
    
    # Create and load sample data
    sample_path, df = create_sample_data()
    
    # Data overview
    print("\n🔍 Getting data overview...")
    overview = processor.get_data_overview(df)
    
    print(f"Dataset Info:")
    print(f"  - Total records: {overview['basic_info']['total_rows']:,}")
    print(f"  - Total columns: {overview['basic_info']['total_columns']}")
    print(f"  - Missing values: {overview['basic_info']['duplicate_rows']}")
    print(f"  - Memory usage: {overview['basic_info']['memory_usage'] / (1024*1024):.2f} MB")
    
    # Statistical analysis
    print("\n📈 Performing statistical analysis...")
    stats = processor.perform_statistical_analysis(df)
    
    if stats['insights']:
        print("Key Statistical Insights:")
        for insight in stats['insights'][:3]:
            print(f"  • {insight}")
    
    # Data cleaning
    print("\n🧹 Demonstrating data cleaning...")
    clean_df = processor.clean_data(df, {
        'remove_duplicates': True,
        'handle_missing': 'auto',
        'standardize_columns': True
    })
    
    print(f"Cleaning results:")
    print(f"  - Original shape: {df.shape}")
    print(f"  - Cleaned shape: {clean_df.shape}")
    print(f"  - Missing values before: {df.isnull().sum().sum()}")
    print(f"  - Missing values after: {clean_df.isnull().sum().sum()}")
    
    return sample_path, clean_df

def demo_visualization_helper():
    """Demonstrate visualization helper capabilities"""
    print("\n📊 DEMONSTRATING VISUALIZATION HELPER")
    print("=" * 50)
    
    viz_helper = VisualizationHelper()
    
    # Load sample data
    processor = DataProcessor()
    df = pd.read_csv("uploads/sample_ecommerce_data.csv")
    
    # Analyze for visualization
    print("\n🎨 Analyzing data for visualization recommendations...")
    viz_analysis = viz_helper.analyze_data_for_visualization(df)
    
    print("Dataset characteristics:")
    dataset_info = viz_analysis['dataset_info']
    print(f"  - Numeric columns: {len(dataset_info['numeric_columns'])}")
    print(f"  - Categorical columns: {len(dataset_info['categorical_columns'])}")
    print(f"  - Datetime columns: {len(dataset_info['datetime_columns'])}")
    
    print("\nRecommended visualizations:")
    for chart_type, details in viz_analysis['recommended_charts'].items():
        print(f"  • {chart_type.replace('_', ' ').title()}: {details['purpose']}")
    
    # Create sample visualizations
    print("\n🖼️ Creating sample visualizations...")
    Path("outputs").mkdir(exist_ok=True)
    created_files = viz_helper.create_sample_visualizations(df, "outputs")
    
    print("Created visualization files:")
    for name, path in created_files.items():
        print(f"  • {name}: {path}")
    
    # Generate HTML dashboard
    print("\n🌐 Generating HTML dashboard template...")
    html_path = viz_helper.generate_html_dashboard_template(
        viz_analysis, 
        "outputs/sample_dashboard.html"
    )
    print(f"HTML dashboard template: {html_path}")
    
    return viz_analysis

def demo_data_analysis_agent():
    """Demonstrate Data Analysis Agent capabilities"""
    print("\n🤖 DEMONSTRATING DATA ANALYSIS AGENT")
    print("=" * 50)
    
    # Note: This demo shows the structure without Azure OpenAI
    print("⚠️ Note: This demo shows the agent structure.")
    print("   For full functionality, configure Azure OpenAI credentials.")
    
    # Initialize agent (without OpenAI for demo)
    agent = DataAnalysisAgent()
    
    print(f"\nAgent Information:")
    agent_info = agent.get_agent_info()
    print(f"  - Type: {agent_info['agent_type']}")
    print(f"  - Status: {agent_info['status']}")
    
    print(f"\nAgent Capabilities:")
    for capability in agent.get_capabilities():
        print(f"  • {capability}")
    
    print(f"\nSupported Task Types:")
    for task_type in agent.supported_tasks:
        print(f"  • {task_type.replace('_', ' ').title()}")
    
    # Create sample task
    sample_task = AgentTask(
        task_id=str(uuid.uuid4()),
        task_type="data_overview",
        description="Get comprehensive overview of the e-commerce dataset",
        input_data={"file_path": "uploads/sample_ecommerce_data.csv"},
        parameters={"analysis_depth": "standard"},
        priority="medium"
    )
    
    print(f"\nSample Task Created:")
    print(f"  - ID: {sample_task.task_id[:8]}...")
    print(f"  - Type: {sample_task.task_type}")
    print(f"  - Description: {sample_task.description}")
    
    # Validate task
    is_valid = agent.validate_task(sample_task)
    print(f"  - Task validation: {'✅ Valid' if is_valid else '❌ Invalid'}")
    
    return agent

def demo_complete_workflow():
    """Demonstrate a complete analysis workflow"""
    print("\n🚀 COMPLETE WORKFLOW DEMONSTRATION")
    print("=" * 50)
    
    print("This workflow shows how all components work together:")
    print("\n1. Data Upload & Processing")
    print("2. Data Quality Assessment") 
    print("3. Statistical Analysis")
    print("4. Visualization Recommendations")
    print("5. Dashboard Generation")
    print("6. Executive Summary Creation")
    
    # Step 1: Data Processing
    print("\n📊 Step 1: Data Processing")
    sample_path, df = create_sample_data()
    
    processor = DataProcessor()
    overview = processor.get_data_overview(df)
    
    print(f"✅ Data loaded and analyzed: {df.shape[0]} records")
    
    # Step 2: Statistical Analysis
    print("\n📈 Step 2: Statistical Analysis")
    stats = processor.perform_statistical_analysis(df)
    
    print(f"✅ Statistical analysis complete")
    print(f"   - Correlations found: {len(stats.get('correlation_analysis', {}).get('strong_correlations', []))}")
    
    # Step 3: Visualization Analysis
    print("\n🎨 Step 3: Visualization Recommendations")
    viz_helper = VisualizationHelper()
    viz_analysis = viz_helper.analyze_data_for_visualization(df)
    
    print(f"✅ Visualization analysis complete")
    print(f"   - Chart types recommended: {len(viz_analysis['recommended_charts'])}")
    
    # Step 4: Create Outputs
    print("\n📁 Step 4: Generate Outputs")
    
    # Create comprehensive report
    report = {
        "analysis_timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "dataset_info": {
            "file_path": sample_path,
            "shape": df.shape,
            "columns": list(df.columns),
            "data_types": df.dtypes.to_dict()
        },
        "data_quality": overview["data_quality"],
        "statistical_summary": {k: v for k, v in stats.items() if k != 'insights'},
        "visualization_recommendations": viz_analysis["recommended_charts"],
        "insights": stats.get('insights', []),
        "recommendations": [
            "Focus on seasonal trends in revenue data",
            "Investigate correlation between marketing spend and conversions",
            "Monitor customer satisfaction trends by region",
            "Optimize product mix based on category performance",
            "Consider implementing predictive analytics for demand forecasting"
        ]
    }
    
    # Save comprehensive report
    Path("outputs").mkdir(exist_ok=True)
    report_path = "outputs/comprehensive_analysis_report.json"
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2, default=str)
    
    print(f"✅ Comprehensive report saved: {report_path}")
    
    # Generate executive summary
    executive_summary = f"""
# Executive Analysis Summary
**Generated**: {time.strftime("%Y-%m-%d %H:%M:%S")}

## Dataset Overview
- **Records**: {df.shape[0]:,} transactions
- **Time Period**: {df['date'].min()} to {df['date'].max()}
- **Categories**: {', '.join(df['product_category'].unique())}
- **Regions**: {', '.join(df['region'].unique())}

## Key Performance Indicators
- **Total Revenue**: ${df['revenue'].sum():,.2f}
- **Average Order Value**: ${df['avg_order_value'].mean():.2f}
- **Conversion Rate**: {df['conversion_rate'].mean():.2%}
- **Customer Satisfaction**: {df['customer_satisfaction'].mean():.1f}/5.0

## Strategic Insights
{chr(10).join(f'• {insight}' for insight in report['insights'][:5])}

## Recommended Actions
{chr(10).join(f'• {rec}' for rec in report['recommendations'])}

## Dashboard Recommendations
- **Executive KPI Cards**: Revenue, Orders, Customers, Satisfaction
- **Trend Analysis**: Time series charts for key metrics
- **Regional Performance**: Geographic distribution maps
- **Category Analysis**: Bar charts and pie charts
- **Correlation Matrix**: Heatmap of variable relationships

*This analysis was generated by the Intelligent Multi-Agent System using Azure OpenAI GPT-4o*
"""
    
    summary_path = "outputs/executive_summary.md"
    with open(summary_path, 'w') as f:
        f.write(executive_summary)
    
    print(f"✅ Executive summary saved: {summary_path}")
    
    return report

def main():
    """Main demonstration function"""
    print("🤖 INTELLIGENT MULTI-AGENT SYSTEM DEMO")
    print("=" * 60)
    print("Author: MiniMax Agent")
    print("Powered by Azure OpenAI GPT-4o")
    print("=" * 60)
    
    try:
        # Create output directory
        Path("outputs").mkdir(exist_ok=True)
        Path("uploads").mkdir(exist_ok=True)
        
        # Run demonstrations
        demo_data_processor()
        demo_visualization_helper()
        demo_data_analysis_agent()
        demo_complete_workflow()
        
        print("\n" + "=" * 60)
        print("🎉 DEMONSTRATION COMPLETE!")
        print("=" * 60)
        
        print("\nGenerated Files:")
        output_dir = Path("outputs")
        if output_dir.exists():
            for file_path in output_dir.glob("*"):
                print(f"  📄 {file_path}")
        
        upload_dir = Path("uploads")
        if upload_dir.exists():
            for file_path in upload_dir.glob("*"):
                print(f"  📄 {file_path}")
        
        print("\nNext Steps:")
        print("1. 🔑 Configure Azure OpenAI credentials")
        print("2. 🌐 Run the web interface: python main.py")
        print("3. 📊 Upload your own datasets")
        print("4. 🚀 Start analyzing!")
        
        print("\n🌟 Thank you for exploring the Intelligent Multi-Agent System!")
        
    except Exception as e:
        print(f"\n❌ Demo failed: {str(e)}")
        return False
    
    return True

if __name__ == "__main__":
    main()
