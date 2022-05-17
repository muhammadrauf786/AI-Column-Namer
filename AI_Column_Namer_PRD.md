# Product Requirements Document (PRD)

**Project Title:** Day 083 - AI Column Namer
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** Data Engineers.

## 1. Executive Summary & Objective
Legacy databases often export CSVs with terrible column names (`col_01`, `x_var_2`, `temp_val`). The "AI Column Namer" inspects a sample of the data inside these cryptic columns and uses an LLM to suggest highly descriptive, standardized, snake_case column names (e.g., `user_email_address`).

## 2. Core Features & Capabilities
- **Data Inspection:** Samples 10 random rows from the dataframe to provide context.
- **Naming Standardization:** LLM is prompted to enforce a strict naming convention (e.g., all lowercase, snake_case, no special characters).
- **In-Place Renaming:** Applies `df.rename()` and saves the cleaned dataset.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Procedural text parsing.
- **Argument Parsing:** `sys.argv`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`.

### 3.1 Required Directory Structure
```text
Day_083_AI_Column_Namer/
├── Day_083_AI_Column_Namer_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── data_sampler.py
│   └── namer_ai.py
└── tests/
    ├── __init__.py
    └── test_namer.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Data Janitor" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup AI Column Namer`.
  - **Commit 2:** Message: `Add LLM renaming logic and schema enforcement`.
  - **Commit 3:** Message: `Integrate with Pandas rename method`.

## 5. Security & Edge Cases
- **Collision Risk:** If the AI accidentally names two columns the exact same thing, Pandas will struggle. The tool must check for duplicate suggestions and append `_1`, `_2` if collisions occur.
