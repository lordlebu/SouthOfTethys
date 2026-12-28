"""Declared family links only. Keep both source paths until lint has checked reciprocity."""

INVERSE = {"parents": "children", "children": "parents",
           "siblings": "siblings", "spouse": "spouse"}


def declarations(characters):
    """Yield (source, relation, target, field path) in stable order, including duplicates."""
    for source, person in sorted(characters.items()):
        if person.get("sample") or person.get("canon") == "draft":
            continue
        relations = person.get("relations")
        if not isinstance(relations, dict):
            continue
        for field, value in sorted(relations.items()):
            # Kavi and Kael use the older singular spellings. Partners need not be spouses.
            kind = {"parent": "parents", "child": "children"}.get(field, field)
            if kind not in INVERSE:
                continue
            for i, target in enumerate(value if isinstance(value, list) else [value]):
                if isinstance(target, str):
                    suffix = f"[{i}]" if isinstance(value, list) else ""
                    yield source, kind, target, f"relations.{field}{suffix}"


def edge(source, kind, target):
    """One parent-first or symmetric edge for either direction of a declaration."""
    if kind == "parents":
        return target, "children", source
    if kind != "children" and target < source:
        return target, kind, source
    return source, kind, target
