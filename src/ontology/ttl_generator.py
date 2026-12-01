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
    # Build metadata by entity
    #

    entity_fields = defaultdict(list)
    entity_synonyms = defaultdict(set)
    entity_measures = defaultdict(list)

    #
    # Fields
    #

    for field in fields:

        entity_fields[
            field.entity
        ].append(field)

        for synonym in field.synonyms:

            entity_synonyms[
                field.entity
            ].add(
                synonym
            )

    #
    # Simple KPI mapping
    #

    entity_names = [
        entity.name
        for entity in entities
    ]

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
    # ENTITIES ONLY
    #

    for entity in entities:

        entity_name = clean_name(
            entity.name
        )

        lines.append(
            f"mmcg:{entity_name}"
        )

        lines.append(
            "    rdf:type owl:Class ;"
        )

        lines.append(
            f'    rdfs:label "{clean_text(entity.name)}" ;'
        )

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

            field_names = sorted(
                list(
                    set(
                        field.field
                        for field in fields_for_entity
                    )
                )
            )

            lines.append(
                f'    mmcg:hasFields "{clean_text(", ".join(field_names[:50]))}" ;'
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

            lines.append(
                f'    mmcg:synonyms "{clean_text(", ".join(synonyms[:50]))}" ;'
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

            measure_names = [
                measure.name
                for measure
                in measures_for_entity
            ]

            lines.append(
                f'    mmcg:measures "{clean_text(", ".join(measure_names))}" ;'
            )

        lines[-1] = lines[-1].rstrip(";")

        lines.append(
            "."
        )

        lines.append(
            ""
        )

    #
    # RELATIONSHIPS
    #

    lines.append(
        "# Relationships"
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

    #
    # Relationship metadata
    #

    seen = set()

    for relationship in relationships:

        relation = clean_name(
            relationship.relationship
        )

        if relation in seen:
            continue

        seen.add(
            relation
        )

        lines.extend(
            [
                f"mmcg:{relation}",
                "    rdf:type owl:Class ;",
                f'    rdfs:comment "{clean_text(relationship.description)}" .',
                ""
            ]
        )

    return "\n".join(
        lines
    )