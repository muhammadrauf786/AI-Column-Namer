import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from namer_ai import resolve_naming_collisions

def test_naming_collisions_resolution():
    # Mappings that map separate columns to same proposed target
    proposed_map = {
        "col_01": "user_name",
        "col_02": "user_name",
        "col_03": "user_name"
    }
    
    clean_map = resolve_naming_collisions(proposed_map)
    
    assert clean_map["col_01"] == "user_name"
    assert clean_map["col_02"] == "user_name_1"
    assert clean_map["col_03"] == "user_name_2"

def test_strict_snakecase_naming():
    proposed_map = {
        "col_01": "User Name ! (Details)"
    }
    
    clean_map = resolve_naming_collisions(proposed_map)
    assert clean_map["col_01"] == "user_name_details"
