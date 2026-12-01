from dataclasses import dataclass


@dataclass
class Entity:

    name: str

    definition: str


@dataclass
class Measure:

    name: str

    definition: str

    measure_type: str


@dataclass
class Relationship:

    source_entity: str

    relationship: str

    target_entity: str

    description: str