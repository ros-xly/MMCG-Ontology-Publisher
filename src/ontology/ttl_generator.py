import re


def clean_name(value):

    value = str(value)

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

    return value.strip("_")


def clean_text(value):

    return (
        str(value)
        .replace('"', "'")
        .replace("\n", " ")
        .replace("\r", "")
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
            "",
        ]
    )

    #
    # Business Entities
    #

    lines.append("# BUSINESS ENTITIES")
    lines.append("")

    for entity in entities:

        entity_name = clean_name(
            entity.name
        )

        lines.extend(
            [
                f"mmcg:{entity_name}",
                "    rdf:type owl:Class ;",
                f'    rdfs:comment "{entity.name} business entity." .',
                ""
            ]
        )

    #
    # Fields
    #

    lines.append("# DATA DICTIONARY FIELDS")
    lines.append("")

    for field in fields:

        field_name = clean_name(
            field.field
        )

        description = clean_text(
            field.definition
        )

        lines.extend(
            [
                f"mmcg:{field_name}",
                "    rdf:type owl:Class ;",
                f'    rdfs:comment "{description}" .',
                ""
            ]
        )

        for synonym in field.synonyms:

            synonym_name = clean_name(
                synonym
            )

            lines.extend(
                [
                    f"mmcg:{synonym_name}",
                    "    rdf:type owl:Class ;",
                    f'    rdfs:comment "Synonym for {field.field}" .',
                    ""
                ]
            )

    #
    # Measures
    #

    lines.append("# MEASURES")
    lines.append("")

    for measure in measures:

        measure_name = clean_name(
            measure.name
        )

        definition = clean_text(
            measure.definition
        )

        lines.extend(
            [
                f"mmcg:{measure_name}",
                "    rdf:type owl:Class ;",
                f'    rdfs:comment "{definition}" .',
                ""
            ]
        )

    #
    # Relationships
    #

    lines.append("# RELATIONSHIPS")
    lines.append("")

    for rel in relationships:

        source = clean_name(
            rel.source_entity
        )

        relation = clean_name(
            rel.relationship
        )

        target = clean_name(
            rel.target_entity
        )

        lines.extend(
            [
                f"mmcg:{source} mmcg:{relation} mmcg:{target} .",
                ""
            ]
        )

        if rel.description:

            lines.extend(
                [
                    f"mmcg:{relation}",
                    "    rdf:type owl:Class ;",
                    f'    rdfs:comment "{clean_text(rel.description)}" .',
                    ""
                ]
            )

    return "\n".join(lines)
