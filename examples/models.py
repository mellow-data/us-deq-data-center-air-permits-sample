"""Typed Python dataclass and CSV/Parquet loader for US State DEQ Data Center & Title V Air Permits Sample Dataset."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Any, List, Optional


@dataclass
class ApifyDeqRecord:
    state: Optional[Any] = None
    agency: Optional[Any] = None
    facility_name: Optional[Any] = None
    permit_number: Optional[Any] = None
    county: Optional[Any] = None
    city: Optional[Any] = None
    record_type: Optional[Any] = None
    permit_type: Optional[Any] = None
    effective_date: Optional[Any] = None
    expiration_date: Optional[Any] = None
    unit_id: Optional[Any] = None
    equipment_category: Optional[Any] = None
    unit_description: Optional[Any] = None
    capacity_value: Optional[Any] = None
    capacity_unit: Optional[Any] = None
    fuel_type: Optional[Any] = None
    pollutant_limits_json: Optional[Any] = None
    is_data_center: Optional[Any] = None
    extraction_method: Optional[Any] = None


def load_sample_csv(path: Path = Path('data/sample.csv')) -> List[ApifyDeqRecord]:
    with path.open('r', encoding='utf-8', newline='') as f:
        return [ApifyDeqRecord(**row) for row in csv.DictReader(f)]
