"""Visualization Helper Utility for the Intelligent Agents System"""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional, Union, Tuple
from pathlib import Path
import logging
import json
from datetime import datetime
from ..config import VISUALIZATION_CONFIG

logger = logging.getLogger(__name__)

class VisualizationHelper:
    """Comprehensive visualization utility for the intelligent agents system"""
    
    def __init__(self):
        """Initialize the visualization helper"""
        self._setup_matplotlib()
        self._setup_plotly()
        self.chart_recommendations = {}
        
    def _setup_matplotlib(self):
        """Setup matplotlib with proper configuration"""
        plt.switch_backend("Agg")  # Non-interactive mode
        config = VISUALIZATION_CONFIG['matplotlib']
        plt.rcParams["font.sans-serif"] = config['font_family']
        plt.rcParams["axes.unicode_minus"] = config['unicode_minus']
        plt.style.use('default')
        
    def _setup_plotly(self):
        """Setup plotly with proper configuration"""
        self.plotly_config = VISUALIZATION_CONFIG['plotly']
        
    def analyze_data_for_visualization(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Analyze dataset to recommend appropriate visualizations
        
        Args:
            df: DataFrame to analyze
            
        Returns:
            Dictionary containing visualization recommendations
        """
        analysis = {
            'dataset_info': {
                'shape': df.shape,
                'numeric_columns': [],
                'categorical_columns': [],
                'datetime_columns': [],
                'text_columns': []
            },
            'recommended_charts': {},
            'dashboard_layout': {},
            'insights': []
        }
        
        # Classify columns by type
        for col in df.columns:
            if df[col].dtype in ['int64', 'float64', 'int32', 'float32']:
                analysis['dataset_info']['numeric_columns'].append(col)
            elif df[col].dtype in ['object', 'string']:
                if df[col].nunique() / len(df) < 0.1:  # Low cardinality suggests categorical
                    analysis['dataset_info']['categorical_columns'].append(col)
                else:
                    analysis['dataset_info']['text_columns'].append(col)
            elif 'datetime' in str(df[col].dtype).lower():
                analysis['dataset_info']['datetime_columns'].append(col)
        
        # Generate chart recommendations
        analysis['recommended_charts'] = self._generate_chart_recommendations(df, analysis['dataset_info'])
        
        # Generate dashboard layout recommendations
        analysis['dashboard_layout'] = self._recommend_dashboard_layout(analysis['recommended_charts'])
        
        # Generate insights
        analysis['insights'] = self._generate_visualization_insights(df, analysis)
        
        return analysis
    
    def _generate_chart_recommendations(self, df: pd.DataFrame, dataset_info: Dict) -> Dict[str, Any]:
        """Generate specific chart recommendations based on data characteristics
        
        Args:
            df: DataFrame to analyze
            dataset_info: Information about dataset structure
            
        Returns:
            Dictionary of chart recommendations
        """
        recommendations = {}
        
        numeric_cols = dataset_info['numeric_columns']
        categorical_cols = dataset_info['categorical_columns']
        datetime_cols = dataset_info['datetime_columns']
        
        # KPI Cards for key metrics
        if numeric_cols:
            recommendations['kpi_cards'] = {
                'type': 'KPI Cards',
                'purpose': 'Display key performance indicators',
                'columns': numeric_cols[:5],  # Top 5 numeric columns
                'priority': 'high',
                'implementation': {
                    'power_bi': 'Card visual with conditional formatting',
                    'html': 'CSS cards with dynamic values'
                }
            }
        
        # Time series charts for temporal data
        if datetime_cols and numeric_cols:
            recommendations['time_series'] = {
                'type': 'Line Charts',
                'purpose': 'Show trends over time',
                'x_axis': datetime_cols[0],
                'y_axis': numeric_cols[:3],
                'priority': 'high',
                'implementation': {
                    'power_bi': 'Line chart with time axis',
                    'html': 'Chart.js or D3.js line chart'
                }
            }
        
        # Distribution charts for numeric data
        if numeric_cols:
            recommendations['distributions'] = {
                'type': 'Histograms/Box Plots',
                'purpose': 'Show data distributions and identify outliers',
                'columns': numeric_cols,
                'priority': 'medium',
                'implementation': {
                    'power_bi': 'Histogram and box plot visuals',
                    'html': 'Plotly.js histograms and box plots'
                }
            }
        
        # Categorical analysis
        if categorical_cols:
            recommendations['categorical_analysis'] = {
                'type': 'Bar Charts/Pie Charts',
                'purpose': 'Analyze categorical distributions',
                'columns': categorical_cols,
                'priority': 'medium',
                'implementation': {
                    'power_bi': 'Bar chart and donut chart visuals',
                    'html': 'Chart.js bar and pie charts'
                }
            }
        
        # Correlation analysis for multiple numeric variables
        if len(numeric_cols) > 1:
            recommendations['correlation'] = {
                'type': 'Correlation Heatmap',
                'purpose': 'Show relationships between numeric variables',
                'columns': numeric_cols,
                'priority': 'medium',
                'implementation': {
                    'power_bi': 'Matrix visual with conditional formatting',
                    'html': 'D3.js heatmap'
                }
            }
        
        # Scatter plots for relationship analysis
        if len(numeric_cols) >= 2:
            recommendations['scatter_analysis'] = {
                'type': 'Scatter Plots',
                'purpose': 'Identify relationships and patterns',
                'x_axis': numeric_cols[0],
                'y_axis': numeric_cols[1:3],
                'color_by': categorical_cols[0] if categorical_cols else None,
                'priority': 'medium',
                'implementation': {
                    'power_bi': 'Scatter chart with play axis',
                    'html': 'Plotly.js scatter plot with animations'
                }
            }
        
        # Geographic analysis if location data detected
        location_indicators = ['lat', 'lon', 'latitude', 'longitude', 'city', 'state', 'country', 'region']
        location_cols = [col for col in df.columns if any(indicator in col.lower() for indicator in location_indicators)]
        
        if location_cols:
            recommendations['geographic'] = {
                'type': 'Map Visualization',
                'purpose': 'Show geographic distribution of data',
                'location_columns': location_cols,
                'value_columns': numeric_cols[:2] if numeric_cols else [],
                'priority': 'medium',
                'implementation': {
                    'power_bi': 'Map visual with filled maps',
                    'html': 'Leaflet.js or Mapbox integration'
                }
            }
        
        return recommendations
    
    def _recommend_dashboard_layout(self, chart_recommendations: Dict) -> Dict[str, Any]:
        """Recommend dashboard layout based on chart recommendations
        
        Args:
            chart_recommendations: Dictionary of chart recommendations
            
        Returns:
            Dashboard layout recommendations
        """
        layout = {
            'layout_type': 'responsive_grid',
            'sections': [],
            'responsive_breakpoints': {
                'mobile': '768px',
                'tablet': '1024px',
                'desktop': '1200px+'
            }
        }
        
        # Header section with KPIs
        if 'kpi_cards' in chart_recommendations:
            layout['sections'].append({
                'section': 'header',
                'charts': ['kpi_cards'],
                'grid_size': '12 columns',
                'position': 'top',
                'height': '20%'
            })
        
        # Main content area
        main_charts = []
        if 'time_series' in chart_recommendations:
            main_charts.append('time_series')
        if 'correlation' in chart_recommendations:
            main_charts.append('correlation')
        
        if main_charts:
            layout['sections'].append({
                'section': 'main_content',
                'charts': main_charts,
                'grid_size': '8 columns',
                'position': 'center-left',
                'height': '60%'
            })
        
        # Sidebar for categorical analysis
        sidebar_charts = []
        if 'categorical_analysis' in chart_recommendations:
            sidebar_charts.append('categorical_analysis')
        if 'distributions' in chart_recommendations:
            sidebar_charts.append('distributions')
        
        if sidebar_charts:
            layout['sections'].append({
                'section': 'sidebar',
                'charts': sidebar_charts,
                'grid_size': '4 columns',
                'position': 'right',
                'height': '60%'
            })
        
        # Footer section for additional analysis
        footer_charts = []
        if 'scatter_analysis' in chart_recommendations:
            footer_charts.append('scatter_analysis')
        if 'geographic' in chart_recommendations:
            footer_charts.append('geographic')
        
        if footer_charts:
            layout['sections'].append({
                'section': 'footer',
                'charts': footer_charts,
                'grid_size': '12 columns',
                'position': 'bottom',
                'height': '20%'
            })
        
        return layout
    
    def _generate_visualization_insights(self, df: pd.DataFrame, analysis: Dict) -> List[str]:
        """Generate insights about visualization opportunities
        
        Args:
            df: DataFrame being analyzed
            analysis: Analysis results
            
        Returns:
            List of insights
        """
        insights = []
        
        dataset_info = analysis['dataset_info']
        
        # Data type insights
        if len(dataset_info['numeric_columns']) > 5:
            insights.append(f"Dataset has {len(dataset_info['numeric_columns'])} numeric variables - consider using correlation heatmap and scatter plot matrix")
        
        if len(dataset_info['categorical_columns']) > 3:
            insights.append(f"Multiple categorical variables detected - recommend creating drill-down hierarchies and filters")
        
        if dataset_info['datetime_columns']:
            insights.append("Time-based data detected - time series analysis and trend charts will provide valuable insights")
        
        # Data size insights
        if len(df) > 100000:
            insights.append("Large dataset detected - consider using aggregated views and sampling for interactive visualizations")
        elif len(df) < 100:
            insights.append("Small dataset - detailed individual record views and comprehensive charts recommended")
        
        # Visualization complexity insights
        chart_count = len(analysis['recommended_charts'])
        if chart_count > 6:
            insights.append("Multiple visualization types recommended - consider creating tabbed or multi-page dashboard")
        
        return insights
    
    def create_sample_visualizations(self, df: pd.DataFrame, output_dir: Union[str, Path]) -> Dict[str, str]:
        """Create sample visualizations for the dataset
        
        Args:
            df: DataFrame to visualize
            output_dir: Directory to save visualizations
            
        Returns:
            Dictionary mapping visualization names to file paths
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        created_files = {}
        
        # Ensure matplotlib is properly configured
        self._setup_matplotlib()
        
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        categorical_cols = df.select_dtypes(include=['object', 'string']).columns.tolist()
        datetime_cols = df.select_dtypes(include=['datetime64']).columns.tolist()
        
        # 1. Data Overview Summary
        if len(df) > 0:
            fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
            
            # Missing values heatmap
            if df.isnull().sum().sum() > 0:
                missing_matrix = df.isnull().astype(int)
                sns.heatmap(missing_matrix, cbar=True, ax=ax1, cmap='viridis')
                ax1.set_title('Missing Values Pattern')
            else:
                ax1.text(0.5, 0.5, 'No Missing Values', ha='center', va='center', transform=ax1.transAxes)
                ax1.set_title('Data Completeness: 100%')
            
            # Data types distribution
            dtype_counts = df.dtypes.value_counts()
            ax2.pie(dtype_counts.values, labels=dtype_counts.index, autopct='%1.1f%%')
            ax2.set_title('Data Types Distribution')
            
            # Dataset size info
            info_text = f\"\"\"Dataset Overview:\n• Rows: {len(df):,}\n• Columns: {len(df.columns)}\n• Numeric: {len(numeric_cols)}\n• Categorical: {len(categorical_cols)}\n• DateTime: {len(datetime_cols)}\n• Memory: {df.memory_usage(deep=True).sum() / 1024**2:.1f} MB\"\"\"\n            ax3.text(0.1, 0.9, info_text, transform=ax3.transAxes, verticalalignment='top', fontsize=10)\n            ax3.axis('off')\n            ax3.set_title('Dataset Statistics')\n            
            # Null percentage by column
            null_pct = (df.isnull().sum() / len(df) * 100).sort_values(ascending=False)\n            if null_pct.sum() > 0:\n                null_pct.head(10).plot(kind='bar', ax=ax4)\n                ax4.set_title('Top 10 Columns by Missing %')\n                ax4.tick_params(axis='x', rotation=45)\n            else:\n                ax4.text(0.5, 0.5, 'No Missing Values in Any Column', ha='center', va='center', transform=ax4.transAxes)\n                ax4.set_title('Missing Values: None')\n            \n            plt.tight_layout()\n            overview_path = output_dir / 'data_overview.png'\n            plt.savefig(overview_path, dpi=300, bbox_inches='tight')\n            plt.close()\n            created_files['data_overview'] = str(overview_path)\n        
        # 2. Numeric Variables Analysis
        if numeric_cols:\n            fig, axes = plt.subplots(2, 2, figsize=(15, 10))\n            axes = axes.flatten()\n            \n            # Distribution of first numeric variable\n            if len(numeric_cols) >= 1:\n                df[numeric_cols[0]].hist(bins=30, ax=axes[0], alpha=0.7)\n                axes[0].set_title(f'Distribution of {numeric_cols[0]}')\n                axes[0].set_xlabel(numeric_cols[0])\n                axes[0].set_ylabel('Frequency')\n            \n            # Box plot for outlier detection\n            if len(numeric_cols) >= 1:\n                df[numeric_cols[:4]].boxplot(ax=axes[1])\n                axes[1].set_title('Box Plot for Outlier Detection')\n                axes[1].tick_params(axis='x', rotation=45)\n            \n            # Correlation heatmap\n            if len(numeric_cols) > 1:\n                corr = df[numeric_cols].corr()\n                sns.heatmap(corr, annot=True, cmap='coolwarm', center=0, ax=axes[2])\n                axes[2].set_title('Correlation Matrix')\n            \n            # Scatter plot of top 2 numeric variables\n            if len(numeric_cols) >= 2:\n                df.plot.scatter(x=numeric_cols[0], y=numeric_cols[1], ax=axes[3], alpha=0.6)\n                axes[3].set_title(f'{numeric_cols[0]} vs {numeric_cols[1]}')\n            \n            plt.tight_layout()\n            numeric_path = output_dir / 'numeric_analysis.png'\n            plt.savefig(numeric_path, dpi=300, bbox_inches='tight')\n            plt.close()\n            created_files['numeric_analysis'] = str(numeric_path)\n        \n        # 3. Categorical Analysis\n        if categorical_cols:\n            n_cats = min(4, len(categorical_cols))\n            fig, axes = plt.subplots(2, 2, figsize=(15, 10))\n            axes = axes.flatten()\n            \n            for i, cat_col in enumerate(categorical_cols[:n_cats]):\n                value_counts = df[cat_col].value_counts().head(10)\n                if len(value_counts) > 0:\n                    value_counts.plot(kind='bar', ax=axes[i])\n                    axes[i].set_title(f'Top 10 Values in {cat_col}')\n                    axes[i].tick_params(axis='x', rotation=45)\n            \n            # Hide empty subplots\n            for i in range(n_cats, 4):\n                axes[i].axis('off')\n            \n            plt.tight_layout()\n            categorical_path = output_dir / 'categorical_analysis.png'\n            plt.savefig(categorical_path, dpi=300, bbox_inches='tight')\n            plt.close()\n            created_files['categorical_analysis'] = str(categorical_path)\n        \n        # 4. Time Series Analysis (if datetime columns exist)\n        if datetime_cols and numeric_cols:\n            fig, axes = plt.subplots(2, 1, figsize=(15, 10))\n            \n            # Convert to datetime if needed\n            date_col = datetime_cols[0]\n            if not pd.api.types.is_datetime64_any_dtype(df[date_col]):\n                df[date_col] = pd.to_datetime(df[date_col], errors='coerce')\n            \n            # Time series plot\n            numeric_col = numeric_cols[0]\n            df_sorted = df.sort_values(date_col)\n            axes[0].plot(df_sorted[date_col], df_sorted[numeric_col])\n            axes[0].set_title(f'{numeric_col} over Time')\n            axes[0].set_xlabel(date_col)\n            axes[0].set_ylabel(numeric_col)\n            \n            # Monthly aggregation if enough data\n            if len(df_sorted) > 30:\n                monthly_agg = df_sorted.set_index(date_col)[numeric_col].resample('M').mean()\n                axes[1].plot(monthly_agg.index, monthly_agg.values, marker='o')\n                axes[1].set_title(f'Monthly Average {numeric_col}')\n                axes[1].set_xlabel('Month')\n                axes[1].set_ylabel(f'Average {numeric_col}')\n            else:\n                axes[1].axis('off')\n                axes[1].text(0.5, 0.5, 'Insufficient data for monthly aggregation', \n                           ha='center', va='center', transform=axes[1].transAxes)\n            \n            plt.tight_layout()\n            timeseries_path = output_dir / 'timeseries_analysis.png'\n            plt.savefig(timeseries_path, dpi=300, bbox_inches='tight')\n            plt.close()\n            created_files['timeseries_analysis'] = str(timeseries_path)\n        \n        logger.info(f\"Created {len(created_files)} sample visualizations in {output_dir}\")\n        return created_files
    
    def generate_powerbi_guidance(self, analysis_results: Dict) -> Dict[str, Any]:
        """Generate step-by-step Power BI dashboard creation guidance
        
        Args:\n            analysis_results: Results from data analysis\n            \n        Returns:\n            Dictionary containing Power BI guidance\n        \"\"\"\n        guidance = {\n            'data_preparation': [],\n            'data_model': [],\n            'visualizations': [],\n            'dashboard_design': [],\n            'dax_formulas': [],\n            'best_practices': []\n        }\n        \n        # Data Preparation Steps\n        guidance['data_preparation'] = [\n            \"1. Import Data: Use 'Get Data' to import your CSV/Excel files\",\n            \"2. Data Profiling: Review column quality, distribution, and profile in Power Query Editor\",\n            \"3. Handle Missing Values: Use 'Replace Values' or 'Fill Down' for missing data\",\n            \"4. Data Type Conversion: Ensure correct data types (Date, Number, Text)\",\n            \"5. Remove Duplicates: Use 'Remove Duplicates' to clean the dataset\",\n            \"6. Create Calculated Columns: Add derived columns if needed using Power Query M\"\n        ]\n        \n        # Data Model Recommendations\n        recommended_charts = analysis_results.get('recommended_charts', {})\n        \n        if 'time_series' in recommended_charts:\n            guidance['data_model'].append(\"Create a Date table using CALENDAR() or CALENDARAUTO() functions\")\n            guidance['data_model'].append(\"Establish relationship between Date table and your fact table\")\n        \n        guidance['data_model'].extend([\n            \"Mark date columns as 'Date' data type in the Model view\",\n            \"Create hierarchies for drill-down analysis (Year > Quarter > Month > Day)\",\n            \"Hide unnecessary columns from Report view\",\n            \"Set default summarization for numeric columns (Sum, Average, etc.)\"\n        ])\n        \n        # Visualization Recommendations\n        for chart_type, details in recommended_charts.items():\n            if chart_type == 'kpi_cards':\n                guidance['visualizations'].append(\"KPI Cards: Use Card visual for key metrics with conditional formatting\")\n            elif chart_type == 'time_series':\n                guidance['visualizations'].append(\"Time Series: Use Line chart with Date on X-axis and metrics on Y-axis\")\n            elif chart_type == 'correlation':\n                guidance['visualizations'].append(\"Correlation: Use Matrix visual with conditional formatting for correlation values\")\n            elif chart_type == 'categorical_analysis':\n                guidance['visualizations'].append(\"Categories: Use Bar chart or Donut chart for categorical distributions\")\n            elif chart_type == 'distributions':\n                guidance['visualizations'].append(\"Distributions: Use Histogram (custom visual) or Box and Whisker plot\")\n        \n        # Dashboard Design Guidelines\n        guidance['dashboard_design'] = [\n            \"1. Layout: Use a clean, hierarchical layout with KPIs at the top\",\n            \"2. Color Scheme: Apply consistent colors using a custom theme\",\n            \"3. Filters: Add page-level filters for date, category, and other key dimensions\",\n            \"4. Navigation: Create bookmarks for different views or drill-down paths\",\n            \"5. Mobile Layout: Design mobile-friendly version in Mobile Layout view\",\n            \"6. Tooltips: Customize tooltips to show additional context\"\n        ]\n        \n        # DAX Formulas\n        guidance['dax_formulas'] = [\n            \"Total Sales = SUM(Sales[Amount])\",\n            \"Previous Month = CALCULATE([Total Sales], PREVIOUSMONTH(Dates[Date]))\",\n            \"YTD Sales = TOTALYTD([Total Sales], Dates[Date])\",\n            \"Growth Rate = DIVIDE([Total Sales] - [Previous Month], [Previous Month], 0)\",\n            \"Running Total = CALCULATE([Total Sales], FILTER(ALL(Dates), Dates[Date] <= MAX(Dates[Date])))\"\n        ]\n        \n        # Best Practices\n        guidance['best_practices'] = [\n            \"Use star schema for optimal performance\",\n            \"Minimize the use of calculated columns; prefer measures\",\n            \"Use variables in DAX for better performance and readability\",\n            \"Implement row-level security if needed\",\n            \"Test performance with realistic data volumes\",\n            \"Use DirectQuery only when necessary; prefer Import mode\",\n            \"Create documentation for complex calculations\",\n            \"Regular refresh schedule for data updates\"\n        ]\n        \n        return guidance\n    \n    def generate_html_dashboard_template(self, analysis_results: Dict, output_path: Union[str, Path]) -> str:\n        \"\"\"Generate HTML dashboard template based on analysis\n        \n        Args:\n            analysis_results: Results from data analysis\n            output_path: Path to save the HTML template\n            \n        Returns:\n            Path to the generated HTML file\n        \"\"\"\n        recommended_charts = analysis_results.get('recommended_charts', {})\n        dashboard_layout = analysis_results.get('dashboard_layout', {})\n        \n        html_template = f\"\"\"\n<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n    <meta charset=\"UTF-8\">\n    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n    <title>Data Analysis Dashboard</title>\n    <script src=\"https://cdn.plot.ly/plotly-latest.min.js\"></script>\n    <script src=\"https://cdn.jsdelivr.net/npm/chart.js\"></script>\n    <link href=\"https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css\" rel=\"stylesheet\">\n    <style>\n        .kpi-card {{\n            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);\n            color: white;\n            border-radius: 10px;\n            padding: 20px;\n            margin: 10px;\n            text-align: center;\n        }}\n        .chart-container {{\n            background: white;\n            border-radius: 8px;\n            padding: 20px;\n            margin: 15px 0;\n            box-shadow: 0 2px 10px rgba(0,0,0,0.1);\n        }}\n        .dashboard-header {{\n            background: linear-gradient(90deg, #2196F3 0%, #21CBF3 100%);\n            color: white;\n            padding: 30px 0;\n            text-align: center;\n        }}\n        body {{\n            background-color: #f5f5f5;\n        }}\n    </style>\n</head>\n<body>\n    <div class=\"dashboard-header\">\n        <h1>Data Analysis Dashboard</h1>\n        <p>Generated by MiniMax Agent - Intelligent Analytics System</p>\n    </div>\n    \n    <div class=\"container-fluid mt-4\">\n        <!-- KPI Section -->\n        {'<div class=\"row\">' if 'kpi_cards' in recommended_charts else '<!-- No KPI cards recommended -->'}\n        {''.join([f'''<div class=\"col-md-2\">\n                <div class=\"kpi-card\">\n                    <h3 id=\"kpi-{i}\">--</h3>\n                    <p>Metric {i+1}</p>\n                </div>\n            </div>''' for i in range(5)]) if 'kpi_cards' in recommended_charts else ''}\n        {'</div>' if 'kpi_cards' in recommended_charts else ''}\n        \n        <!-- Main Charts Section -->\n        <div class=\"row mt-4\">\n            <!-- Time Series Chart -->\n            {'<div class=\"col-md-8\">' if 'time_series' in recommended_charts else '<!-- No time series chart -->'}\n            {'<div class=\"chart-container\"><div id=\"timeSeriesChart\" style=\"height: 400px;\"></div></div>' if 'time_series' in recommended_charts else ''}\n            {'</div>' if 'time_series' in recommended_charts else ''}\n            \n            <!-- Categorical Analysis -->\n            {'<div class=\"col-md-4\">' if 'categorical_analysis' in recommended_charts else '<!-- No categorical analysis -->'}\n            {'<div class=\"chart-container\"><div id=\"categoryChart\" style=\"height: 400px;\"></div></div>' if 'categorical_analysis' in recommended_charts else ''}\n            {'</div>' if 'categorical_analysis' in recommended_charts else ''}\n        </div>\n        \n        <!-- Secondary Charts Section -->\n        <div class=\"row mt-4\">\n            <!-- Correlation Heatmap -->\n            {'<div class=\"col-md-6\">' if 'correlation' in recommended_charts else '<!-- No correlation chart -->'}\n            {'<div class=\"chart-container\"><div id=\"correlationChart\" style=\"height: 400px;\"></div></div>' if 'correlation' in recommended_charts else ''}\n            {'</div>' if 'correlation' in recommended_charts else ''}\n            \n            <!-- Distribution Chart -->\n            {'<div class=\"col-md-6\">' if 'distributions' in recommended_charts else '<!-- No distribution chart -->'}\n            {'<div class=\"chart-container\"><div id=\"distributionChart\" style=\"height: 400px;\"></div></div>' if 'distributions' in recommended_charts else ''}\n            {'</div>' if 'distributions' in recommended_charts else ''}\n        </div>\n        \n        <!-- Geographic Section -->\n        {'<div class=\"row mt-4\">' if 'geographic' in recommended_charts else '<!-- No geographic chart -->'}\n        {'<div class=\"col-md-12\"><div class=\"chart-container\"><div id=\"mapChart\" style=\"height: 500px;\"></div></div></div>' if 'geographic' in recommended_charts else ''}\n        {'</div>' if 'geographic' in recommended_charts else ''}\n    </div>\n    \n    <script>\n        // Dashboard initialization\n        document.addEventListener('DOMContentLoaded', function() {{\n            initializeDashboard();\n        }});\n        \n        function initializeDashboard() {{\n            // Load data and create visualizations\n            // This is a template - replace with actual data loading logic\n            \n            // Sample KPI updates\n            {'updateKPIs();' if 'kpi_cards' in recommended_charts else '// No KPIs to update'}\n            \n            // Sample chart creation\n            {'createTimeSeriesChart();' if 'time_series' in recommended_charts else '// No time series chart'}\n            {'createCategoryChart();' if 'categorical_analysis' in recommended_charts else '// No category chart'}\n            {'createCorrelationChart();' if 'correlation' in recommended_charts else '// No correlation chart'}\n            {'createDistributionChart();' if 'distributions' in recommended_charts else '// No distribution chart'}\n            {'createMapChart();' if 'geographic' in recommended_charts else '// No map chart'}\n        }}\n        \n        function updateKPIs() {{\n            // Sample KPI data - replace with actual data\n            const kpiData = [1234, 567, 89, 12, 3456];\n            kpiData.forEach((value, index) => {{\n                document.getElementById(`kpi-${{index}}`).textContent = value.toLocaleString();\n            }});\n        }}\n        \n        function createTimeSeriesChart() {{\n            // Sample time series data\n            const trace = {{\n                x: ['2023-01', '2023-02', '2023-03', '2023-04', '2023-05'],\n                y: [10, 15, 13, 17, 19],\n                type: 'scatter',\n                mode: 'lines+markers',\n                name: 'Trend'\n            }};\n            \n            const layout = {{\n                title: 'Time Series Analysis',\n                xaxis: {{ title: 'Date' }},\n                yaxis: {{ title: 'Value' }}\n            }};\n            \n            Plotly.newPlot('timeSeriesChart', [trace], layout);\n        }}\n        \n        function createCategoryChart() {{\n            const trace = {{\n                x: ['Category A', 'Category B', 'Category C', 'Category D'],\n                y: [20, 14, 23, 25],\n                type: 'bar'\n            }};\n            \n            const layout = {{\n                title: 'Category Distribution'\n            }};\n            \n            Plotly.newPlot('categoryChart', [trace], layout);\n        }}\n        \n        function createCorrelationChart() {{\n            const z = [\n                [1, 0.8, 0.6, 0.4],\n                [0.8, 1, 0.7, 0.3],\n                [0.6, 0.7, 1, 0.5],\n                [0.4, 0.3, 0.5, 1]\n            ];\n            \n            const trace = {{\n                z: z,\n                type: 'heatmap',\n                colorscale: 'RdBu'\n            }};\n            \n            const layout = {{\n                title: 'Correlation Matrix'\n            }};\n            \n            Plotly.newPlot('correlationChart', [trace], layout);\n        }}\n        \n        function createDistributionChart() {{\n            const trace = {{\n                x: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],\n                type: 'histogram'\n            }};\n            \n            const layout = {{\n                title: 'Data Distribution'\n            }};\n            \n            Plotly.newPlot('distributionChart', [trace], layout);\n        }}\n        \n        function createMapChart() {{\n            // Placeholder for map visualization\n            document.getElementById('mapChart').innerHTML = '<p class=\"text-center\">Map visualization would be implemented here with geographic data</p>';\n        }}\n    </script>\n</body>\n</html>\n        \"\"\"\n        \n        output_path = Path(output_path)\n        with open(output_path, 'w', encoding='utf-8') as f:\n            f.write(html_template)\n        \n        logger.info(f\"HTML dashboard template created: {output_path}\")\n        return str(output_path)\n    \n    def export_visualization_config(self, analysis_results: Dict, output_path: Union[str, Path]) -> None:\n        \"\"\"Export visualization configuration for future use\n        \n        Args:\n            analysis_results: Analysis results to export\n            output_path: Path to save configuration\n        \"\"\"\n        config = {\n            'timestamp': datetime.now().isoformat(),\n            'analysis_results': analysis_results,\n            'chart_libraries': {\n                'plotly': 'https://cdn.plot.ly/plotly-latest.min.js',\n                'chartjs': 'https://cdn.jsdelivr.net/npm/chart.js',\n                'bootstrap': 'https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css'\n            },\n            'color_schemes': {\n                'primary': '#2196F3',\n                'secondary': '#21CBF3',\n                'success': '#4CAF50',\n                'warning': '#FF9800',\n                'error': '#F44336',\n                'gradient': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)'\n            }\n        }\n        \n        output_path = Path(output_path)\n        with open(output_path, 'w') as f:\n            json.dump(config, f, indent=2, default=str)\n        \n        logger.info(f\"Visualization configuration exported: {output_path}\")\n