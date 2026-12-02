import re


def clean_name(value):

    if value is None:
        return "Unknown"

    value = str(value).strip()

    value = re.sub(
        r"[^A-Za-z0-9_]",
        "_",
        value
    )

    value = re.sub(
        r"_+",
        "_",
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
    # PREFIXES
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
    # ENTITY DEFINITIONS
    #

    entity_field_lookup = {}

    for field in fields:

        entity_field_lookup.setdefault(
            field.entity,
            []
        ).append(field)

    #
    # CLASSES
    #

    created_entities = set()

    for entity in entities:

        entity_name = clean_name(
            entity.name
        )

        if entity_name in created_entities:
            continue

        created_entities.add(
            entity_name
        )

        entity_fields = entity_field_lookup.get(
            entity.name,
            []
        )

        #
        # Build entity description
        #

        descriptions = []

        if entity_fields:

            definitions = []

            synonyms = set()

            for field in entity_fields:

                if field.definition:

                    definitions.append(
                        field.definition
                    )

                for synonym in field.synonyms:

                    synonyms.add(
                        synonym
                    )

            if definitions:

                descriptions.append(
                    definitions[0]
                )

        lines.append(
            f"fabric:{entity_name} a owl:Class;"
        )

        if descriptions:

            lines.append(
                f'    rdfs:comment "{clean_text(descriptions[0])}";'
            )

        lines.append(
            f'    rdfs:label "{clean_text(entity.name)}";'
        )

        #
        # Synonyms
        #

        if entity_fields:

            entity_synonyms = set()

            for field in entity_fields:

                for synonym in field.synonyms:

                    if synonym:

                        entity_synonyms.add(
                            synonym
                        )

            for synonym in sorted(entity_synonyms):

                lines.append(
                    f'    skos:altLabel "{clean_text(synonym)}";'
                )

        lines.append(
            f'    <urn:fabric-internal:name> "{entity_name}".'
        )

        lines.append("")

    #
    # FIELDS
    #

    seen_fields = set()

    for field in fields:

        property_name = clean_name(
            field.field
        )

        if property_name in seen_fields:
            continue

        seen_fields.add(
            property_name
        )

        entity_name = clean_name(
            field.entity
        )

        lines.append(
            f"fabric:{property_name} a owl:DatatypeProperty;"
        )

        lines.append(
            f"    rdfs:domain fabric:{entity_name};"
        )

        lines.append(
            f'    rdfs:label "{clean_text(field.field)}";'
        )

        if field.definition:

            lines.append(
                f'    rdfs:comment "{clean_text(field.definition)}";'
            )

        for synonym in field.synonyms:

            if synonym:

                lines.append(
                    f'    skos:altLabel "{clean_text(synonym)}";'
                )

        lines.append(
            "    rdfs:range xsd:string."
        )

        lines.append("")

    #
    # RELATIONSHIPS
    #

    created_relationships = set()

    for relationship in relationships:

        source_entity = clean_name(
            relationship.source_entity
        )

        target_entity = clean_name(
            relationship.target_entity
        )

        #
        # Ignore self relationships
        #

        if source_entity == target_entity:
            continue

        relationship_name = (
            f"{source_entity}_to_{target_entity}"
        )

        if relationship_name in created_relationships:
            continue

        created_relationships.add(
            relationship_name
        )

        lines.append(
            f"fabric:{relationship_name} a owl:ObjectProperty;"
        )

        lines.append(
            f"    rdfs:domain fabric:{source_entity};"
        )

        lines.append(
            f'    rdfs:label "{clean_text(relationship.relationship)}";'
        )

        lines.append(
            f"    rdfs:range fabric:{target_entity};"
        )

        if relationship.description:

            lines.append(
                f'    rdfs:comment "{clean_text(relationship.description)}";'
            )

        lines.append(
            f'    <urn:fabric-internal:name> "{relationship_name}".'
        )

        lines.append("")

    return "\n".join(
        lines
    )
