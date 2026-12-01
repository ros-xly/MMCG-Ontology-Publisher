import re
from collections import defaultdict


def clean_name(value):

    if value is None:
        return "Unknown"

    value = str(value)

    value = re.sub(
        r'[^A-Za-z0-9]',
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

    if value is None:
        return ""

    return (
        str(value)
        .replace('"', "'")
        .replace("\n", " ")
        .replace("\r", " ")
        .strip()
    )


def generate_ttl(
    entities,
    fields,
    measures,
    relationships
):

    lines = []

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
    # Build lookup metadata
    #

    entity_fields = defaultdict(list)
    entity_synonyms = defaultdict(set)
    entity_measures = defaultdict(list)

    for field in fields:

        entity_fields[field.entity].append(
            field
        )

        for synonym in field.synonyms:

            if synonym:

                entity_synonyms[
                    field.entity
                ].add(
                    synonym
                )

    entity_names = [
        entity.name
        for entity in entities
    ]

    #
    # KPI Mapping
    #

    for measure in measures:

        measure_name = (
            measure.name.lower()
        )

        for entity_name in entity_names:

            if (
                entity_name.lower().replace(
                    " ",
                    ""
                )
                in measure_name
            ):

                entity_measures[
                    entity_name
                ].append(
                    measure
                )

    #
    # ENTITIES
    #

    for entity in entities:

        entity_name = clean_name(
            entity.name
        )

        description_parts = []

        #
        # Fields
        #

        fields_for_entity = (
            entity_fields.get(
                entity.name,
                []
            )
        )

        if fields_for_entity:

            description_parts.append(
                "Fields:"
            )

            for field in sorted(
                fields_for_entity,
                key=lambda x: x.field
            )[:30]:

                description_parts.append(
                    f"- {field.field}"
                )

        #
        # Synonyms
        #

        synonyms = sorted(
            list(
                entity_synonyms.get(
                    entity.name,
                    []
                )
            )
        )

        if synonyms:

            description_parts.append(
                ""
            )

            description_parts.append(
                "Business Terms:"
            )

            for synonym in synonyms[:30]:

                description_parts.append(
                    f"- {synonym}"
                )

        #
        # Measures
        #

        measures_for_entity = (
            entity_measures.get(
                entity.name,
                []
            )
        )

        if measures_for_entity:

            description_parts.append(
                ""
            )

            description_parts.append(
                "Measures:"
            )

            for measure in measures_for_entity:

                description_parts.append(
                    f"- {measure.name}"
                )

        description = clean_text(
            " ".join(
                description_parts
            )
        )

        lines.extend(
            [
                f"mmcg:{entity_name}",
                "    rdf:type owl:Class ;",
                f'    rdfs:label "{clean_text(entity.name)}" ;',
                f'    rdfs:comment "{description}" .',
                ""
            ]
        )

    #
    # RELATIONSHIPS
    #

    lines.append(
        "# OBJECT PROPERTIES"
    )

    lines.append(
        ""
    )

    seen_relationships = set()

    for relationship in relationships:

        relation = clean_name(
            relationship.relationship
        )

        if relation in seen_relationships:
            continue

        seen_relationships.add(
            relation
        )

        lines.extend(
            [
                f"mmcg:{relation}",
                "    rdf:type owl:ObjectProperty ;",
                f'    rdfs:comment "{clean_text(relationship.description)}" .',
                ""
            ]
        )

    #
    # LINKS
    #

    lines.append(
        "# RELATIONSHIP LINKS"
    )

    lines.append(
        ""
    )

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

        lines.extend(
            [
                f"mmcg:{source}",
                f"    mmcg:{relation}",
                f"    mmcg:{target} .",
                ""
            ]
        )

    return "\n".join(
        lines
    )