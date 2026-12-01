def clean_name(
    value
):

    return (

        str(value)

        .replace(" ", "_")

        .replace("-", "_")

        .replace("/", "_")

        .replace("(", "")

        .replace(")", "")

        .replace("%", "Percent")

    )


def generate_ttl(

    entities,

    measures,

    relationships

):

    lines = []

    lines.append(
        "@prefix mmcg: <https://ontology.mmcg.co.uk/> ."
    )

    lines.append(
        "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> ."
    )

    lines.append(
        "@prefix owl: <http://www.w3.org/2002/07/owl#> ."
    )

    lines.append(
        "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> ."
    )

    lines.append("")

    # =====================================
    # ENTITIES
    # =====================================

    seen = set()

    for entity in entities:

        entity_name = clean_name(
            entity.name
        )

        if entity_name in seen:

            continue

        seen.add(
            entity_name
        )

        definition = (
            entity.definition
            .replace('"', "")
        )

        lines.extend(

            [

                f"mmcg:{entity_name}",

                "    rdf:type owl:Class ;",

                f'    rdfs:comment "{definition}" .',

                ""

            ]

        )

    # =====================================
    # MEASURES
    # =====================================

    for measure in measures:

        measure_name = clean_name(
            measure.name
        )

        definition = (

            measure.definition
            .replace('"', "")

        )

        lines.extend(

            [

                f"mmcg:{measure_name}",

                "    rdf:type owl:NamedIndividual ;",

                f'    rdfs:comment "{definition}" ;',

                f'    rdfs:label "{measure.measure_type}" .',

                ""

            ]

        )

    # =====================================
    # RELATIONSHIPS
    # =====================================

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

            f"mmcg:{source} "
            f"mmcg:{relation} "
            f"mmcg:{target} ."

        )

    return "\n".join(
        lines
    )