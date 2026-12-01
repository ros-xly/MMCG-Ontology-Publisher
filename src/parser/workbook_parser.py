from openpyxl import load_workbook

from ontology.ontology_models import (
    Entity,
    Measure,
    Relationship
)


def parse_workbook(
    workbook_path
):

    workbook = load_workbook(
        workbook_path
    )

    entities = []

    measures = []

    relationships = []

    # =====================
    # DATA DICTIONARY
    # =====================

    if (
        "Data Dictionary"
        in workbook.sheetnames
    ):

        sheet = workbook[
            "Data Dictionary"
        ]

        for row in (
            sheet.iter_rows(
                min_row=2,
                values_only=True
            )
        ):

            entities.append(

                Entity(

                    name=str(
                        row[1]
                    ),

                    definition=str(
                        row[3]
                    )

                )

            )

    # =====================
    # MEASURES
    # =====================

    if (
        "Measures"
        in workbook.sheetnames
    ):

        sheet = workbook[
            "Measures"
        ]

        for row in (
            sheet.iter_rows(
                min_row=2,
                values_only=True
            )
        ):

            measures.append(

                Measure(

                    name=str(
                        row[0]
                    ),

                    definition=str(
                        row[1]
                    ),

                    measure_type=str(
                        row[2]
                    )

                )

            )

    # =====================
    # ENTITY RELATIONSHIPS
    # =====================

    if (
        "Entity Relationships"
        in workbook.sheetnames
    ):

        sheet = workbook[
            "Entity Relationships"
        ]

        for row in (
            sheet.iter_rows(
                min_row=2,
                values_only=True
            )
        ):

            relationships.append(

                Relationship(

                    source_entity=str(
                        row[0]
                    ),

                    relationship=str(
                        row[3]
                    ),

                    target_entity=str(
                        row[4]
                    ),

                    description=""

                )

            )

    return (

        entities,

        measures,

        relationships

    )