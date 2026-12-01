from parser.workbook_parser import (
    parse_workbook
)


workbook_path = input(
    "Workbook Path: "
)

entities, measures, relationships = (

    parse_workbook(
        workbook_path
    )

)

print(
    f"\nEntities: {len(entities)}"
)

print(
    f"Measures: {len(measures)}"
)

print(
    f"Relationships: {len(relationships)}"
)