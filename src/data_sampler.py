"""
Day 083 - AI Column Namer
src/data_sampler.py

Extracts sample values from DataFrames to build profiling contexts for AI models.
"""

import pandas as pd
from typing import Dict

def sample_dataset_for_columns(df: pd.DataFrame, num_samples: int = 10) -> Dict[str, list]:
    """
    Samples up to num_samples random rows.
    Returns a dictionary of column_name -> list_of_samples.
    """
    if len(df) == 0:
        return {col: [] for col in df.columns}
        
    sample_df = df.sample(n=min(len(df), num_samples), random_state=42)
    
    samples_dict = {}
    for col in df.columns:
        samples_dict[col] = sample_df[col].dropna().astype(str).tolist()
        
    return samples_dict
