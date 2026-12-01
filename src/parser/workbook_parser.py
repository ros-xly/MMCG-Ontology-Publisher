from openpyxl import load_workbook

from ontology.ontology_models import (
    BusinessEntity,
    BusinessField,
    BusinessMeasure,
    BusinessRelationship
)


def safe_string(value):

    if value is None:
        return ""

    return str(value).strip()


def parse_workbook(workbook_path):

    workbook = load_workbook(
        workbook_path,
        data_only=True
    )

    entities = {}
    fields = []
    measures = []
    relationships = []

    #
    # Relationship lookup
    #

    relationship_lookup = {}

    if "Relationship Metadata" in workbook.sheetnames:

        sheet = workbook["Relationship Metadata"]

        for row in sheet.iter_rows(
            min_row=2,
            values_only=True
        ):

            relationship_name = safe_string(row[4])
            description = safe_string(row[5])

            relationship_lookup[
                relationship_name
            ] = description

    #
    # Entity Relationships
    #

    table_to_entity = {}

    if "Entity Relationships" in workbook.sheetnames:

        sheet = workbook["Entity Relationships"]

        for row in sheet.iter_rows(
            min_row=2,
            values_only=True
        ):

            source_entity = safe_string(row[0])
            source_table = safe_string(row[1])
            source_field = safe_string(row[2])

            relationship = safe_string(row[3])

            target_entity = safe_string(row[4])
            target_table = safe_string(row[5])
            target_field = safe_string(row[6])

            if source_entity:

                entities[source_entity] = (
                    BusinessEntity(
                        name=source_entity
                    )
                )

            if target_entity:

                entities[target_entity] = (
                    BusinessEntity(
                        name=target_entity
                    )
                )

            if source_table:
                table_to_entity[
                    source_table
                ] = source_entity

            if target_table:
                table_to_entity[
                    target_table
                ] = target_entity

            relationships.append(
                BusinessRelationship(
                    source_entity=source_entity,
                    source_table=source_table,
                    source_column=source_field,

                    relationship=relationship,

                    target_entity=target_entity,
                    target_table=target_table,
                    target_column=target_field,

                    description=
                    relationship_lookup.get(
                        relationship,
                        ""
                    )
                )
            )

    #
    # Data Dictionary
    #

    if "Data Dictionary" in workbook.sheetnames:

        sheet = workbook["Data Dictionary"]

        for row in sheet.iter_rows(
            min_row=2,
            values_only=True
        ):

            table_name = safe_string(row[0])
            field_name = safe_string(row[1])

            definition = safe_string(row[3])
            synonym_text = safe_string(row[4])

            synonyms = [
                x.strip()
                for x in synonym_text.split(",")
                if x.strip()
            ]

            entity_name = (
                table_to_entity.get(
                    table_name,
                    table_name
                )
            )

            fields.append(
                BusinessField(
                    table=table_name,
                    entity=entity_name,
                    field=field_name,
                    definition=definition,
                    synonyms=synonyms
                )
            )

    #
    # Measures
    #

    if "Measures" in workbook.sheetnames:

        sheet = workbook["Measures"]

        for row in sheet.iter_rows(
            min_row=2,
            values_only=True
        ):

            measures.append(
                BusinessMeasure(
                    name=safe_string(row[0]),
                    definition=safe_string(row[1]),
                    measure_type=safe_string(row[2])
                )
            )

    return (
        list(entities.values()),
        fields,
        measures,
        relationships
    )