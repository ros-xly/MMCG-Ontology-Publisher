from pathlib import Path

from parser.workbook_parser import (
    parse_workbook
)

from ontology.ttl_generator import (
    generate_ttl
)


def main():

    #
    # Get workbook path
    #

    workbook_path = (
        input("Workbook Path: ")
        .strip()
        .strip('"')
    )

    workbook_file = Path(
        workbook_path
    )

    #
    # Parse workbook
    #

    (
        entities,
        fields,
        measures,
        relationships
    ) = parse_workbook(
        workbook_path
    )

    #
    # Summary statistics
    #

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

    #
    # Generate ontology
    #

    ttl = generate_ttl(
        entities,
        fields,
        measures,
        relationships
    )

    #
    # Build output file name
    #
    # Example:
    # P2P Test Ontology Workbook.xlsx
    # ->
    # P2P Test Ontology Workbook_Final_Ontology_TTL.ttl
    #

    output_filename = (
        f"{workbook_file.stem}_Final_Ontology_TTL.ttl"
    )

    output_folder = Path(
        r"C:\Users\ros.crossley\OneDrive - MMCG\Documents\Github Projects\MMCG-Ontology-Publisher\outputs"
    )

    output_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = (
        output_folder /
        output_filename
    )

    #
    # Save file
    #

    output_file.write_text(
        ttl,
        encoding="utf-8"
    )

    #
    # Confirmation
    #

    print(
        f"\nTTL File Created:\n{output_file}"
    )


if __name__ == "__main__":
    main()