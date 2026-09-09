"""
CSV data loader.
Loads schemes and student records from CSV files.
Falls back to hardcoded rules when CSVs are missing or empty.
"""

import pandas as pd
import os
import logging
from typing import Optional
from pathlib import Path

logger = logging.getLogger(__name__)

# Get absolute paths to CSV files (relative to this module's directory)
BASE_DIR = Path(__file__).parent.parent  # Go up from data/ to FRIYEN/
DATA_DIR = BASE_DIR / "data"

SCHEMES_CSV_PATH = str(DATA_DIR / "schemes.csv")
STUDENTS_CSV_PATH = str(DATA_DIR / "students.csv")

SCHEMES_REQUIRED_COLUMNS = [
    "scheme_id", "name", "benefit_type", "benefit_value",
    "max_income", "allowed_communities", "req_govt_school",
    "req_female", "req_first_graduate", "req_disability",
    "min_marks", "conflict_with", "official_go", "source_url"
]

STUDENTS_REQUIRED_COLUMNS = [
    "student_id", "community", "annual_income", "gender",
    "studied_govt_school", "is_first_graduate", "has_disability",
    "course_type", "institution_type", "marks_percentage",
    "scheme_applied", "scheme_approved", "rejection_reason"
]


def validate_csv(path: str, required_columns: list) -> bool:
    """Validate that a CSV file has the required columns."""
    try:
        if not os.path.exists(path):
            return False
        df = pd.read_csv(path, nrows=0)
        return all(col in df.columns for col in required_columns)
    except Exception as e:
        logger.warning(f"CSV validation failed for {path}: {str(e)}")
        return False


def load_schemes() -> Optional[pd.DataFrame]:
    """
    Load schemes from CSV.
    Returns DataFrame if valid and non-empty, None otherwise.
    """
    if not os.path.exists(SCHEMES_CSV_PATH):
        logger.debug(f"Schemes CSV not found at {SCHEMES_CSV_PATH}")
        return None

    if not validate_csv(SCHEMES_CSV_PATH, SCHEMES_REQUIRED_COLUMNS):
        logger.warning(f"Schemes CSV has invalid headers. Falling back to hardcoded rules.")
        return None

    try:
        df = pd.read_csv(SCHEMES_CSV_PATH)
        if df.empty:
            logger.debug("Schemes CSV is empty. Using hardcoded rules.")
            return None
        logger.info(f"Loaded {len(df)} schemes from CSV dataset.")
        return df
    except Exception as e:
        logger.error(f"Error loading schemes CSV: {str(e)}")
        return None


def load_student_records() -> Optional[pd.DataFrame]:
    """
    Load student records from CSV.
    Returns DataFrame if valid and non-empty, None otherwise.
    """
    if not os.path.exists(STUDENTS_CSV_PATH):
        logger.debug(f"Students CSV not found at {STUDENTS_CSV_PATH}")
        return None

    if not validate_csv(STUDENTS_CSV_PATH, STUDENTS_REQUIRED_COLUMNS):
        logger.warning(f"Students CSV has invalid headers.")
        return None

    try:
        df = pd.read_csv(STUDENTS_CSV_PATH)
        if df.empty:
            logger.debug("Students CSV is empty.")
            return None
        logger.info(f"Loaded {len(df)} student records from CSV dataset.")
        return df
    except Exception as e:
        logger.error(f"Error loading students CSV: {str(e)}")
        return None


def is_dataset_ready() -> bool:
    """Check if both required CSV datasets are loaded and non-empty."""
    schemes_df = load_schemes()
    students_df = load_student_records()
    return schemes_df is not None and students_df is not None


def get_dataset_status() -> dict:
    """Get status of dataset loading."""
    schemes_df = load_schemes()
    students_df = load_student_records()

    return {
        "dataset_active": schemes_df is not None and students_df is not None,
        "schemes_rows": len(schemes_df) if schemes_df is not None else 0,
        "student_rows": len(students_df) if students_df is not None else 0,
        "schemes_csv_exists": os.path.exists(SCHEMES_CSV_PATH),
        "students_csv_exists": os.path.exists(STUDENTS_CSV_PATH),
        "dataset_source": "csv_dataset" if (schemes_df is not None and students_df is not None) else "hardcoded_rules"
    }


def convert_csv_scheme_to_dict(row: pd.Series) -> dict:
    """Convert a CSV row to a scheme dictionary."""
    communities = set()
    if pd.notna(row.get("allowed_communities")):
        comm_str = str(row.get("allowed_communities", "")).strip()
        if comm_str:
            communities = set(c.strip() for c in comm_str.split(",") if c.strip())

    return {
        "scheme_id": row.get("scheme_id"),
        "name": row.get("name"),
        "benefit_type": row.get("benefit_type"),
        "benefit_value": float(row.get("benefit_value", 0)),
        "max_income": float(row.get("max_income", float("inf"))),
        "allowed_communities": communities,
        "req_govt_school": bool(row.get("req_govt_school", False)),
        "req_female": bool(row.get("req_female", False)),
        "req_first_graduate": bool(row.get("req_first_graduate", False)),
        "req_disability": bool(row.get("req_disability", False)),
        "min_marks": float(row.get("min_marks", 0.0)),
        "official_go": row.get("official_go"),
        "source_url": row.get("source_url"),
    }
