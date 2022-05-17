"""
Day 083 - AI Column Namer
src/namer_ai.py

Queries OpenAI to deduce column names, runs deduplication logic, and renames columns.
CLI entry point.
"""

import os
import sys
import json
import re
import pandas as pd
from pathlib import Path
import openai
from dotenv import load_dotenv

from .data_sampler import sample_dataset_for_columns

load_dotenv()

def resolve_naming_collisions(mapping: dict) -> dict:
    """Detects duplicate column names in values and appends numerical suffixes to prevent collisions."""
    seen = {}
    resolved = {}
    
    for orig, proposed in mapping.items():
        # Ensure strict snake_case and format
        clean_name = proposed.lower().strip()
        clean_name = re.sub(r"[^a-z0-9_]", "", clean_name)
        clean_name = re.sub(r"_+", "_", clean_name)
        
        if not clean_name:
            clean_name = "column"
            
        if clean_name in seen:
            seen[clean_name] += 1
            new_name = f"{clean_name}_{seen[clean_name]}"
        else:
            seen[clean_name] = 0
            new_name = clean_name
            
        resolved[orig] = new_name
        
    return resolved

def query_ai_column_names(samples_dict: dict) -> dict:
    """Asks OpenAI to evaluate column names based on data samples."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        # Static fallback naming map
        return {k: f"clean_{k}" for k in samples_dict.keys()}
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are an expert Data Schema Auditor.\n"
        "Examine the cryptic column names and their sample data values.\n"
        "Suggest descriptive, standardized, lowercase, snake_case column names.\n"
        "Return a JSON object containing exactly a single key 'mapping' of { 'original_name': 'proposed_name' }."
    )
    
    user_prompt = f"Cryptic Column Samples:\n{json.dumps(samples_dict, indent=2)}"
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.1,
            response_format={"type": "json_object"}
        )
        data = json.loads(response.choices[0].message.content.strip())
        return data.get("mapping", {})
    except Exception as e:
        print(f"⚠️ OpenAI column naming failed: {e}")
        return {k: f"clean_{k}" for k in samples_dict.keys()}

def rename_dataset_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Performs sampling, queries OpenAI, resolves collisions, and renames columns."""
    df = df.copy()
    samples = sample_dataset_for_columns(df)
    
    print("🧠 Querying AI to analyze data samples and suggest schema names...")
    raw_mapping = query_ai_column_names(samples)
    
    print("⚙️ Resolving duplicate mapping names or naming collisions...")
    clean_mapping = resolve_naming_collisions(raw_mapping)
    
    return df.rename(columns=clean_mapping)

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m namer_ai [csv_path] [output_csv_path (optional)]")
        sys.exit(1)
        
    csv_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else csv_path.parent / f"renamed_{csv_path.name}"
    
    if not csv_path.exists():
        print(f"❌ File not found at {csv_path}")
        sys.exit(1)
        
    df = pd.read_csv(csv_path)
    
    print(f"⚙️ Running Column Namer pipeline on: {csv_path}...")
    renamed_df = rename_dataset_columns(df)
    
    renamed_df.to_csv(output_path, index=False)
    print(f"🎉 Schema columns renamed successfully! Output saved to: {output_path}")

if __name__ == "__main__":
    main()
