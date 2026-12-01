from pathlib import Path

from parser.workbook_parser import (
    parse_workbook
)

from ontology.ttl_generator import (
    generate_ttl
)


workbook_path = (
    input(
        "Workbook Path: "
    )
    .strip()
    .strip('"')
)

(
    entities,
    fields,
    measures,
    relationships
) = parse_workbook(
    workbook_path
)

print(
    f"\nEntities: {len(entities)}"
)

print(
    f"Fields: {len(fields)}"
)

print(
    f"Measures: {len(measures)}"
)

print(
    f"Relationships: {len(relationships)}"
)

ttl = generate_ttl(
    entities,
    fields,
    measures,
    relationships
)

output_file = Path(
    r"C:\Users\ros.crossley\OneDrive - MMCG\Documents\Github Projects\MMCG-Ontology-Publisher\outputs\MMCG_P2P_Ontology.ttl"
)

output_file.parent.mkdir(
    parents=True,
    exist_ok=True
)

output_file.write_text(
    ttl,
    encoding="utf-8"
)

print(
    f"\nTTL File Created:\n{output_file}"
)