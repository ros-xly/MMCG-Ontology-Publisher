import re


def clean_name(value):

    if value is None:
        return "Unknown"

    value = str(value)

    value = value.replace('"', '')
    value = value.replace("'", '')
    value = value.replace('[', '_')
    value = value.replace(']', '_')
    value = value.replace('(', '_')
    value = value.replace(')', '_')
    value = value.replace(',', '_')
    value = value.replace('%', 'Percent')
    value = value.replace('&', 'And')
    value = value.replace('=', '_')
    value = value.replace('/', '_')
    value = value.replace('-', '_')

    value = re.sub(
        r'[^A-Za-z0-9_]',
        '_',
        value
    )

    value = re.sub(
        r'_+',
        '_',
        value
    )

    value = value.strip('_')

    if not value:
        value = "Unknown"

    if value[0].isdigit():
        value = f"Field_{value}"

    return value


def clean_text(value):

    if value is None:
        return ""

    return (
        str(value)
        .replace('"', "'")
        .replace("\n", " ")
        .replace("\r", " ")
        .replace("\t", " ")
        .strip()
    )


def generate_ttl(
    entities,
    fields,
    measures,
    relationships
):

    lines = []

    #
    # Prefixes
    #

    lines.extend(
        [
            "@prefix mmcg: <https://ontology.mmcg.co.uk/> .",
            "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .",
            "@prefix owl: <http://www.w3.org/2002/07/owl#> .",
            "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
            ""
        ]
    )

    #
    # Business Entities
    #

    lines.append("# BUSINESS ENTITIES")
    lines.append("")

    generated_entities = set()

    for entity in entities:

        entity_name = clean_name(
            entity.name
        )

        if entity_name in generated_entities:
            continue

        generated_entities.add(
            entity_name
        )

        lines.extend(
            [
                f"mmcg:{entity_name}",
                "    rdf:type owl:Class ;",
                f'    rdfs:comment "{clean_text(entity.name)} business entity." .',
                ""
            ]
        )

    #
    # Data Dictionary
    #

    lines.append("# DATA DICTIONARY FIELDS")
    lines.append("")

    generated_fields = set()

    for field in fields:

        field_name = clean_name(
            field.field
        )

        if field_name in generated_fields:
            continue

        generated_fields.add(
            field_name
        )

        definition = clean_text(
            field.definition
        )

        lines.extend(
            [
                f"mmcg:{field_name}",
                "    rdf:type owl:Class ;",
                f'    rdfs:comment "{definition}" .',
                ""
            ]
        )

        #
        # Synonyms
        #

        for synonym in field.synonyms:

            synonym_name = clean_name(
                synonym
            )

            if not synonym_name:
                continue

            lines.extend(
                [
                    f"mmcg:{synonym_name}",
                    "    rdf:type owl:Class ;",
                    f'    rdfs:comment "Synonym for {clean_text(field.field)}" .',
                    ""
                ]
            )

    #
    # Measures
    #

    lines.append("# MEASURES")
    lines.append("")

    generated_measures = set()

    for measure in measures:

        measure_name = clean_name(
            measure.name
        )

        if measure_name in generated_measures:
            continue

        generated_measures.add(
            measure_name
        )

        lines.extend(
            [
                f"mmcg:{measure_name}",
                "    rdf:type owl:Class ;",
                f'    rdfs:comment "{clean_text(measure.definition)}" .',
                ""
            ]
        )

    #
    # Relationship Classes
    #

    relationship_classes = set()

    for relationship in relationships:

        relation_name = clean_name(
            relationship.relationship
        )

        if relation_name in relationship_classes:
            continue

        relationship_classes.add(
            relation_name
        )

        lines.extend(
            [
                f"mmcg:{relation_name}",
                "    rdf:type owl:Class ;",
                f'    rdfs:comment "{clean_text(relationship.description)}" .',
                ""
            ]
        )

    #
    # Relationship Links
    #

    lines.append("# RELATIONSHIPS")
    lines.append("")

    for relationship in relationships:

        source = clean_name(
            relationship.source_entity
        )

        relation = clean_name(
            relationship.relationship
        )

        target = clean_name(
            relationship.target_entity
        )

        lines.append(
            f"mmcg:{source} mmcg:{relation} mmcg:{target} ."
        )

    return "\n".join(
        lines
    )