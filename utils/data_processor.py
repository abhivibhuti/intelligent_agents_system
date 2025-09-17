"""Data Processing Utility for the Intelligent Agents System"""

import pandas as pd
import numpy as np
import json
import logging
from typing import Dict, List, Any, Optional, Union, Tuple
from pathlib import Path
import io
from datetime import datetime, timedelta
from scipy import stats
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
import openpyxl

logger = logging.getLogger(__name__)

class DataProcessor:
    """Comprehensive data processing utility for the intelligent agents system"""
    
    def __init__(self):
        """Initialize the data processor"""
        self.supported_formats = ['.csv', '.xlsx', '.xls', '.json', '.parquet']
        self.data_cache = {}
    
    def load_data(self, file_path: Union[str, Path], **kwargs) -> pd.DataFrame:
        """Load data from various file formats
        
        Args:
            file_path: Path to the data file
            **kwargs: Additional parameters for pandas read functions
            
        Returns:
            DataFrame containing the loaded data
            
        Raises:
            ValueError: If file format is not supported
            FileNotFoundError: If file doesn't exist
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        file_ext = file_path.suffix.lower()
        
        try:
            if file_ext == '.csv':
                df = pd.read_csv(file_path, **kwargs)
            elif file_ext in ['.xlsx', '.xls']:
                df = pd.read_excel(file_path, **kwargs)
            elif file_ext == '.json':
                df = pd.read_json(file_path, **kwargs)
            elif file_ext == '.parquet':
                df = pd.read_parquet(file_path, **kwargs)
            else:
                raise ValueError(f"Unsupported file format: {file_ext}")
            
            logger.info(f"Successfully loaded data from {file_path}: {df.shape[0]} rows, {df.shape[1]} columns")
            
            # Cache the data
            self.data_cache[str(file_path)] = df.copy()
            
            return df
            
        except Exception as e:
            logger.error(f"Error loading data from {file_path}: {str(e)}")
            raise
    
    def load_multiple_datasets(self, file_paths: List[Union[str, Path]]) -> Dict[str, pd.DataFrame]:
        """Load multiple datasets
        
        Args:
            file_paths: List of file paths
            
        Returns:
            Dictionary mapping file names to DataFrames
        """
        datasets = {}
        
        for file_path in file_paths:
            try:
                file_path = Path(file_path)
                df = self.load_data(file_path)
                datasets[file_path.stem] = df
            except Exception as e:
                logger.warning(f"Failed to load {file_path}: {str(e)}")
                continue
        
        return datasets
    
    def get_data_overview(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Get comprehensive overview of the dataset
        
        Args:
            df: DataFrame to analyze
            
        Returns:
            Dictionary containing data overview
        """
        overview = {
            'basic_info': {
                'shape': df.shape,
                'total_rows': len(df),
                'total_columns': len(df.columns),
                'memory_usage': df.memory_usage(deep=True).sum(),
                'duplicate_rows': df.duplicated().sum()
            },
            'column_info': {},
            'data_types': df.dtypes.to_dict(),
            'missing_values': df.isnull().sum().to_dict(),
            'missing_percentage': (df.isnull().sum() / len(df) * 100).to_dict(),
            'summary_statistics': {},
            'data_quality': {}
        }
        
        # Column-wise analysis
        for col in df.columns:
            col_info = {
                'dtype': str(df[col].dtype),
                'non_null_count': df[col].count(),
                'null_count': df[col].isnull().sum(),
                'null_percentage': (df[col].isnull().sum() / len(df)) * 100,
                'unique_values': df[col].nunique(),
                'unique_percentage': (df[col].nunique() / len(df)) * 100
            }
            
            if df[col].dtype in ['object', 'string']:
                col_info.update({
                    'most_frequent': df[col].mode().iloc[0] if not df[col].mode().empty else None,
                    'max_length': df[col].astype(str).str.len().max() if not df[col].empty else 0,
                    'avg_length': df[col].astype(str).str.len().mean() if not df[col].empty else 0
                })
            elif df[col].dtype in ['int64', 'float64', 'int32', 'float32']:
                col_info.update({
                    'min': df[col].min(),
                    'max': df[col].max(),
                    'mean': df[col].mean(),
                    'median': df[col].median(),
                    'std': df[col].std(),
                    'q25': df[col].quantile(0.25),
                    'q75': df[col].quantile(0.75),
                    'outliers_iqr': self._detect_outliers_iqr(df[col])
                })
            
            overview['column_info'][col] = col_info
        
        # Summary statistics
        try:
            overview['summary_statistics'] = df.describe(include='all').to_dict()
        except Exception:
            overview['summary_statistics'] = df.describe().to_dict()
        
        # Data quality assessment
        overview['data_quality'] = self._assess_data_quality(df)
        
        return overview
    
    def _detect_outliers_iqr(self, series: pd.Series) -> int:
        """Detect outliers using IQR method
        
        Args:
            series: Pandas series to analyze
            
        Returns:
            Number of outliers detected
        """
        if series.dtype not in ['int64', 'float64', 'int32', 'float32']:
            return 0
        
        Q1 = series.quantile(0.25)
        Q3 = series.quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        outliers = series[(series < lower_bound) | (series > upper_bound)]
        return len(outliers)
    
    def _assess_data_quality(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Assess overall data quality
        
        Args:
            df: DataFrame to assess
            
        Returns:
            Dictionary containing quality metrics
        """
        quality = {
            'completeness_score': (1 - df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100,
            'duplicate_score': (1 - df.duplicated().sum() / len(df)) * 100,
            'consistency_issues': [],
            'recommendations': []
        }
        
        # Check for consistency issues
        if df.isnull().sum().sum() > 0:
            quality['consistency_issues'].append('Missing values detected')
            quality['recommendations'].append('Consider data imputation or removal of incomplete records')
        
        if df.duplicated().sum() > 0:
            quality['consistency_issues'].append('Duplicate records detected')
            quality['recommendations'].append('Remove or investigate duplicate records')
        
        # Check for potential data type issues
        for col in df.columns:
            if df[col].dtype == 'object':
                # Check if numeric data is stored as string
                try:
                    pd.to_numeric(df[col], errors='coerce')
                    numeric_ratio = pd.to_numeric(df[col], errors='coerce').notna().sum() / len(df[col])
                    if numeric_ratio > 0.8:
                        quality['consistency_issues'].append(f'Column {col} may contain numeric data stored as text')
                        quality['recommendations'].append(f'Consider converting {col} to numeric type')
                except:
                    pass
        
        return quality
    
    def clean_data(self, df: pd.DataFrame, cleaning_config: Optional[Dict] = None) -> pd.DataFrame:
        """Clean the dataset based on configuration
        
        Args:
            df: DataFrame to clean
            cleaning_config: Configuration for cleaning operations
            
        Returns:
            Cleaned DataFrame
        """
        if cleaning_config is None:
            cleaning_config = {
                'remove_duplicates': True,
                'handle_missing': 'auto',
                'outlier_treatment': 'cap',
                'standardize_columns': True
            }
        
        df_clean = df.copy()
        
        # Remove duplicates
        if cleaning_config.get('remove_duplicates', True):
            initial_rows = len(df_clean)
            df_clean = df_clean.drop_duplicates()
            removed_duplicates = initial_rows - len(df_clean)
            if removed_duplicates > 0:
                logger.info(f"Removed {removed_duplicates} duplicate rows")
        
        # Handle missing values
        missing_strategy = cleaning_config.get('handle_missing', 'auto')
        if missing_strategy != 'none':
            df_clean = self._handle_missing_values(df_clean, missing_strategy)
        
        # Handle outliers
        outlier_strategy = cleaning_config.get('outlier_treatment', 'none')
        if outlier_strategy != 'none':
            df_clean = self._handle_outliers(df_clean, outlier_strategy)
        
        # Standardize column names
        if cleaning_config.get('standardize_columns', True):
            df_clean.columns = [col.strip().lower().replace(' ', '_').replace('-', '_') 
                              for col in df_clean.columns]
        
        return df_clean
    
    def _handle_missing_values(self, df: pd.DataFrame, strategy: str) -> pd.DataFrame:
        """Handle missing values in the dataset
        
        Args:
            df: DataFrame to process
            strategy: Strategy for handling missing values
            
        Returns:
            DataFrame with missing values handled
        """
        df_processed = df.copy()
        
        for col in df_processed.columns:
            missing_pct = df_processed[col].isnull().sum() / len(df_processed)
            
            if missing_pct == 0:
                continue
            
            if missing_pct > 0.5 and strategy == 'auto':
                # Drop columns with more than 50% missing values
                df_processed = df_processed.drop(columns=[col])
                logger.info(f"Dropped column {col} due to high missing percentage: {missing_pct:.2%}")
                continue
            
            if df_processed[col].dtype in ['object', 'string']:
                # For categorical data, use mode or 'Unknown'
                if strategy == 'auto':
                    mode_value = df_processed[col].mode()
                    fill_value = mode_value.iloc[0] if not mode_value.empty else 'Unknown'
                else:
                    fill_value = 'Unknown'
                df_processed[col] = df_processed[col].fillna(fill_value)
            
            elif df_processed[col].dtype in ['int64', 'float64', 'int32', 'float32']:
                # For numerical data, use mean or median
                if strategy == 'auto' or strategy == 'mean':
                    fill_value = df_processed[col].mean()
                elif strategy == 'median':
                    fill_value = df_processed[col].median()
                else:
                    fill_value = 0
                df_processed[col] = df_processed[col].fillna(fill_value)
        
        return df_processed
    
    def _handle_outliers(self, df: pd.DataFrame, strategy: str) -> pd.DataFrame:
        """Handle outliers in the dataset
        
        Args:
            df: DataFrame to process
            strategy: Strategy for handling outliers ('cap', 'remove', 'transform')
            
        Returns:
            DataFrame with outliers handled
        """
        df_processed = df.copy()
        
        for col in df_processed.columns:
            if df_processed[col].dtype in ['int64', 'float64', 'int32', 'float32']:
                Q1 = df_processed[col].quantile(0.25)
                Q3 = df_processed[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                
                outlier_mask = (df_processed[col] < lower_bound) | (df_processed[col] > upper_bound)
                
                if outlier_mask.sum() > 0:
                    if strategy == 'cap':
                        df_processed.loc[df_processed[col] < lower_bound, col] = lower_bound
                        df_processed.loc[df_processed[col] > upper_bound, col] = upper_bound
                    elif strategy == 'remove':
                        df_processed = df_processed[~outlier_mask]
                    elif strategy == 'transform':
                        # Log transformation for positive values
                        if df_processed[col].min() > 0:
                            df_processed[col] = np.log1p(df_processed[col])
        
        return df_processed
    
    def perform_statistical_analysis(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Perform comprehensive statistical analysis
        
        Args:
            df: DataFrame to analyze
            
        Returns:
            Dictionary containing statistical analysis results
        """
        analysis = {
            'descriptive_stats': {},
            'correlation_analysis': {},
            'distribution_analysis': {},
            'relationships': {},
            'insights': []
        }
        
        # Descriptive statistics
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            analysis['descriptive_stats'] = df[numeric_cols].describe().to_dict()
        
        # Correlation analysis
        if len(numeric_cols) > 1:
            corr_matrix = df[numeric_cols].corr()
            analysis['correlation_analysis'] = {
                'correlation_matrix': corr_matrix.to_dict(),
                'strong_correlations': self._find_strong_correlations(corr_matrix)
            }
        
        # Distribution analysis
        for col in numeric_cols:
            if df[col].notna().sum() > 0:
                analysis['distribution_analysis'][col] = {
                    'skewness': float(stats.skew(df[col].dropna())),
                    'kurtosis': float(stats.kurtosis(df[col].dropna())),
                    'normality_test': self._test_normality(df[col].dropna())
                }
        
        # Generate insights
        analysis['insights'] = self._generate_statistical_insights(df, analysis)
        
        return analysis
    
    def _find_strong_correlations(self, corr_matrix: pd.DataFrame, threshold: float = 0.7) -> List[Dict]:
        """Find strong correlations in the correlation matrix
        
        Args:
            corr_matrix: Correlation matrix
            threshold: Threshold for strong correlation
            
        Returns:
            List of strong correlations
        """
        strong_corrs = []
        
        for i in range(len(corr_matrix.columns)):
            for j in range(i + 1, len(corr_matrix.columns)):
                corr_value = corr_matrix.iloc[i, j]
                if abs(corr_value) >= threshold:
                    strong_corrs.append({
                        'variable1': corr_matrix.columns[i],
                        'variable2': corr_matrix.columns[j],
                        'correlation': float(corr_value),
                        'strength': 'strong' if abs(corr_value) >= 0.8 else 'moderate'
                    })
        
        return strong_corrs
    
    def _test_normality(self, series: pd.Series) -> Dict[str, Any]:
        """Test normality of a series
        
        Args:
            series: Series to test
            
        Returns:
            Dictionary with normality test results
        """
        if len(series) < 8:
            return {'test': 'insufficient_data', 'p_value': None, 'is_normal': None}
        
        try:
            statistic, p_value = stats.shapiro(series)
            return {
                'test': 'shapiro_wilk',
                'statistic': float(statistic),
                'p_value': float(p_value),
                'is_normal': p_value > 0.05
            }
        except Exception:
            return {'test': 'failed', 'p_value': None, 'is_normal': None}
    
    def _generate_statistical_insights(self, df: pd.DataFrame, analysis: Dict) -> List[str]:
        """Generate insights from statistical analysis
        
        Args:
            df: Original DataFrame
            analysis: Statistical analysis results
            
        Returns:
            List of insights
        """
        insights = []
        
        # Data completeness insights
        missing_pct = (df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100
        if missing_pct > 10:
            insights.append(f"Dataset has {missing_pct:.1f}% missing values, which may impact analysis quality")
        elif missing_pct < 5:
            insights.append("Dataset has excellent completeness with minimal missing values")
        
        # Correlation insights
        if 'strong_correlations' in analysis.get('correlation_analysis', {}):
            strong_corrs = analysis['correlation_analysis']['strong_correlations']
            if strong_corrs:
                insights.append(f"Found {len(strong_corrs)} strong correlations between variables")
                # Highlight the strongest correlation
                strongest = max(strong_corrs, key=lambda x: abs(x['correlation']))
                insights.append(f"Strongest correlation: {strongest['variable1']} and {strongest['variable2']} (r={strongest['correlation']:.3f})")
        
        # Distribution insights
        distribution_analysis = analysis.get('distribution_analysis', {})
        skewed_vars = [var for var, stats in distribution_analysis.items() 
                      if abs(stats.get('skewness', 0)) > 1]
        if skewed_vars:
            insights.append(f"Variables with high skewness detected: {', '.join(skewed_vars)}")
        
        return insights
    
    def find_relationships(self, datasets: Dict[str, pd.DataFrame]) -> Dict[str, Any]:
        """Find relationships between multiple datasets
        
        Args:
            datasets: Dictionary of dataset name to DataFrame
            
        Returns:
            Dictionary containing relationship analysis
        """
        relationships = {
            'common_columns': {},
            'potential_joins': [],
            'schema_comparison': {},
            'recommendations': []
        }
        
        dataset_names = list(datasets.keys())
        
        # Find common columns
        for i, name1 in enumerate(dataset_names):
            for name2 in dataset_names[i+1:]:
                common_cols = set(datasets[name1].columns) & set(datasets[name2].columns)
                if common_cols:
                    relationships['common_columns'][f"{name1}_vs_{name2}"] = list(common_cols)
                    
                    # Analyze potential for joining
                    join_analysis = self._analyze_join_potential(datasets[name1], datasets[name2], common_cols)
                    if join_analysis['joinable_columns']:
                        relationships['potential_joins'].append({
                            'dataset1': name1,
                            'dataset2': name2,
                            'join_columns': join_analysis['joinable_columns'],
                            'join_quality': join_analysis['quality_score']
                        })
        
        # Schema comparison
        for name, df in datasets.items():
            relationships['schema_comparison'][name] = {
                'columns': list(df.columns),
                'dtypes': df.dtypes.to_dict(),
                'shape': df.shape
            }
        
        # Generate recommendations
        relationships['recommendations'] = self._generate_relationship_recommendations(relationships)
        
        return relationships
    
    def _analyze_join_potential(self, df1: pd.DataFrame, df2: pd.DataFrame, common_cols: set) -> Dict:
        """Analyze the potential for joining two datasets
        
        Args:
            df1: First DataFrame
            df2: Second DataFrame
            common_cols: Common columns between datasets
            
        Returns:
            Dictionary with join analysis
        """
        joinable_columns = []
        
        for col in common_cols:
            if col in df1.columns and col in df2.columns:
                # Check data types
                if df1[col].dtype == df2[col].dtype:
                    # Check for unique values ratio
                    unique_ratio1 = df1[col].nunique() / len(df1)
                    unique_ratio2 = df2[col].nunique() / len(df2)
                    
                    # Check for overlapping values
                    common_values = set(df1[col].dropna()) & set(df2[col].dropna())
                    overlap_ratio = len(common_values) / max(df1[col].nunique(), df2[col].nunique())
                    
                    if overlap_ratio > 0.1:  # At least 10% overlap
                        joinable_columns.append({
                            'column': col,
                            'overlap_ratio': overlap_ratio,
                            'unique_ratio_df1': unique_ratio1,
                            'unique_ratio_df2': unique_ratio2
                        })
        
        quality_score = sum(col['overlap_ratio'] for col in joinable_columns) / max(len(joinable_columns), 1)
        
        return {
            'joinable_columns': joinable_columns,
            'quality_score': quality_score
        }
    
    def _generate_relationship_recommendations(self, relationships: Dict) -> List[str]:
        """Generate recommendations based on relationship analysis
        
        Args:
            relationships: Relationship analysis results
            
        Returns:
            List of recommendations
        """
        recommendations = []
        
        # Join recommendations
        potential_joins = relationships.get('potential_joins', [])
        if potential_joins:
            high_quality_joins = [j for j in potential_joins if j['join_quality'] > 0.5]
            if high_quality_joins:
                recommendations.append(f"Found {len(high_quality_joins)} high-quality potential joins between datasets")
                best_join = max(high_quality_joins, key=lambda x: x['join_quality'])
                recommendations.append(f"Best join opportunity: {best_join['dataset1']} and {best_join['dataset2']} on {len(best_join['join_columns'])} columns")
        
        # Schema alignment recommendations
        schemas = relationships.get('schema_comparison', {})
        if len(schemas) > 1:
            column_counts = [len(schema['columns']) for schema in schemas.values()]
            if max(column_counts) / min(column_counts) > 2:
                recommendations.append("Significant schema differences detected - consider data harmonization")
        
        return recommendations
    
    def export_analysis_results(self, analysis_results: Dict, output_path: Union[str, Path]) -> None:
        """Export analysis results to file
        
        Args:
            analysis_results: Analysis results to export
            output_path: Output file path
        """
        output_path = Path(output_path)
        
        if output_path.suffix.lower() == '.json':
            with open(output_path, 'w') as f:
                json.dump(analysis_results, f, indent=2, default=str)
        elif output_path.suffix.lower() == '.xlsx':
            # Export to Excel with multiple sheets
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                for key, value in analysis_results.items():
                    if isinstance(value, dict) and len(value) > 0:
                        try:
                            df = pd.DataFrame(value)
                            df.to_excel(writer, sheet_name=key[:31], index=False)
                        except:
                            # If can't convert to DataFrame, save as text
                            df = pd.DataFrame({'Analysis': [str(value)]})
                            df.to_excel(writer, sheet_name=key[:31], index=False)
        else:
            # Default to JSON
            with open(output_path.with_suffix('.json'), 'w') as f:
                json.dump(analysis_results, f, indent=2, default=str)
        
        logger.info(f"Analysis results exported to {output_path}")
