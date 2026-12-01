from dataclasses import dataclass
from typing import List


@dataclass
class BusinessEntity:
    name: str


@dataclass
class BusinessField:
    table: str
    entity: str
    field: str
    definition: str
    synonyms: List[str]


@dataclass
class BusinessMeasure:
    name: str
    definition: str
    measure_type: str


@dataclass
class BusinessRelationship:
    source_entity: str
    source_table: str
    source_column: str

    relationship: str

    target_entity: str
    target_table: str
    target_column: str

    description: str