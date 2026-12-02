import re


def clean_name(value):

    if value is None:
        return "Unknown"

    value = str(value).strip()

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

    #
    # Prefixes
    #

    lines.extend(
        [
            "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .",
            "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
            "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .",
            "@prefix owl: <http://www.w3.org/2002/07/owl#> .",
            "@prefix skos: <http://www.w3.org/2004/02/skos/core#> .",
            "@prefix fabric: <https://ontology.mmcg.co.uk#> .",
            ""
        ]
    )

    #
    # ENTITY CLASSES
    #

    entity_names_done = set()

    for entity in entities:

        entity_name = clean_name(
            entity.name
        )

        if entity_name in entity_names_done:
            continue

        entity_names_done.add(
            entity_name
        )

        lines.extend(
            [
                f"fabric:{entity_name} a owl:Class ;",
                f'    rdfs:label "{clean_text(entity.name)}" .',
                ""
            ]
        )

    #
    # DATATYPE PROPERTIES
    #

    properties_done = set()

    for field in fields:

        property_name = clean_name(
            field.field
        )

        if property_name in properties_done:
            continue

        properties_done.add(
            property_name
        )

        entity_name = clean_name(
            field.entity
        )

        lines.append(
            f"fabric:{property_name} a owl:DatatypeProperty ;"
        )

        lines.append(
            f"    rdfs:domain fabric:{entity_name} ;"
        )

        lines.append(
            f'    rdfs:label "{clean_text(field.field)}" ;'
        )

        #
        # Definition
        #

        if field.definition:

            lines.append(
                f'    rdfs:comment "{clean_text(field.definition)}" ;'
            )

        #
        # Synonyms
        #

        if field.synonyms:

            for synonym in field.synonyms:

                synonym = clean_text(
                    synonym
                )

                if synonym:

                    lines.append(
                        f'    skos:altLabel "{synonym}" ;'
                    )

        lines.append(
            "    rdfs:range xsd:string ."
        )

        lines.append(
            ""
        )

    #
    # MEASURES
    #

    measures_done = set()

    for measure in measures:

        measure_name = clean_name(
            measure.name
        )

        if measure_name in measures_done:
            continue

        measures_done.add(
            measure_name
        )

        lines.extend(
            [
                f"fabric:{measure_name} a owl:Class ;",
                f'    rdfs:label "{clean_text(measure.name)}" ;',
                f'    rdfs:comment "{clean_text(measure.definition)}" .',
                ""
            ]
        )

    #
    # RELATIONSHIPS
    #

    relationships_done = set()

    for relationship in relationships:

        source_entity = clean_name(
            relationship.source_entity
        )

        target_entity = clean_name(
            relationship.target_entity
        )

        rel_name = clean_name(
            relationship.relationship
        )

        property_name = (
            f"{source_entity}_to_{target_entity}"
        )

        if property_name in relationships_done:
            continue

        relationships_done.add(
            property_name
        )

        lines.append(
            f"fabric:{property_name} a owl:ObjectProperty ;"
        )

        lines.append(
            f"    rdfs:domain fabric:{source_entity} ;"
        )

        lines.append(
            f'    rdfs:label "{clean_text(relationship.relationship)}" ;'
        )

        lines.append(
            f"    rdfs:range fabric:{target_entity} ;"
        )

        if relationship.description:

            lines.append(
                f'    rdfs:comment "{clean_text(relationship.description)}" ;'
            )

        # replace last ; with .
        lines[-1] = lines[-1].rstrip(";") + " ."

        lines.append("")
    
    return "\n".join(lines)