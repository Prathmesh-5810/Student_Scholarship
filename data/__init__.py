"""
Data module initialization.
Exports data loading functions.
"""

from .loader import (
    load_schemes,
    load_student_records,
    is_dataset_ready,
    get_dataset_status,
    convert_csv_scheme_to_dict,
    validate_csv,
)

__all__ = [
    "load_schemes",
    "load_student_records",
    "is_dataset_ready",
    "get_dataset_status",
    "convert_csv_scheme_to_dict",
    "validate_csv",
]
