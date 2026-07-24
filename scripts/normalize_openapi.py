"""Normalize the Marqeta OpenAPI schema for Python client generation.

The upstream schema contains component names that differ only by casing or
snake case. ``openapi-python-client`` normalizes those names to identical
Python identifiers, rejects the duplicate models, and then omits dependent
schemas and endpoints.

This script gives the conflicting components distinct names and updates every
local ``$ref`` that points to them.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from ruamel.yaml import YAML

DEFAULT_SOURCE = Path("openapi/CoreAPI.yaml")
DEFAULT_TARGET = Path("openapi/CoreAPI.normalized.yaml")

SCHEMA_RENAMES = {
    "CardResponse": "CreditCardResponse",
    "customer_due_diligence_request": "CustomerDueDiligenceRequestAlias",
    "ExpirationOffset": "CardProductExpirationOffset",
    "MerchantScope": "CardGroupMerchantScope",
    "order_scope": "GpaOrderScope",
    "VelocityControlResponse": "CardGroupVelocityControlResponse",
}


def rewrite_refs(value: Any, references: dict[str, str]) -> int:
    """Recursively rewrite matching OpenAPI references and return the count."""

    rewritten = 0

    if isinstance(value, dict):
        for key, child in value.items():
            if key == "$ref" and child in references:
                value[key] = references[child]
                rewritten += 1
            else:
                rewritten += rewrite_refs(child, references)
    elif isinstance(value, list):
        for child in value:
            rewritten += rewrite_refs(child, references)

    return rewritten


def normalize(source: Path, target: Path) -> int:
    """Normalize ``source`` and write the resulting OpenAPI document to ``target``."""

    if source.resolve() == target.resolve():
        raise ValueError("Source and target must be different files")
    if not source.is_file():
        raise FileNotFoundError(f"OpenAPI source does not exist: {source}")

    loader = YAML(typ="safe")
    document = loader.load(source)
    if not isinstance(document, dict):
        raise ValueError("OpenAPI source must contain a YAML mapping")

    try:
        schemas = document["components"]["schemas"]
    except (KeyError, TypeError) as error:
        raise ValueError("OpenAPI source does not define components.schemas") from error

    if not isinstance(schemas, dict):
        raise ValueError("OpenAPI components.schemas must be a mapping")

    for old_name, new_name in SCHEMA_RENAMES.items():
        if old_name not in schemas:
            raise ValueError(f"Expected schema was not found: {old_name}")
        if new_name in schemas:
            raise ValueError(f"Normalized schema already exists: {new_name}")

    references = {
        f"#/components/schemas/{old_name}": f"#/components/schemas/{new_name}"
        for old_name, new_name in SCHEMA_RENAMES.items()
    }

    for old_name, new_name in SCHEMA_RENAMES.items():
        schemas[new_name] = schemas.pop(old_name)

    rewritten = rewrite_refs(document, references)

    old_references = set(references)
    remaining_old_references: list[str] = []

    def collect_old_refs(value: Any) -> None:
        if isinstance(value, dict):
            for key, child in value.items():
                if key == "$ref" and child in old_references:
                    remaining_old_references.append(child)
                else:
                    collect_old_refs(child)
        elif isinstance(value, list):
            for child in value:
                collect_old_refs(child)

    collect_old_refs(document)
    if remaining_old_references:
        raise ValueError(
            "Failed to rewrite references: "
            + ", ".join(sorted(set(remaining_old_references)))
        )

    target.parent.mkdir(parents=True, exist_ok=True)

    writer = YAML()
    writer.default_flow_style = False
    with target.open("w", encoding="utf-8") as output:
        writer.dump(document, output)

    return rewritten


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""

    parser = argparse.ArgumentParser(
        description="Normalize Marqeta OpenAPI schema names for Python generation."
    )
    parser.add_argument(
        "source",
        nargs="?",
        type=Path,
        default=DEFAULT_SOURCE,
        help=f"source OpenAPI YAML (default: {DEFAULT_SOURCE})",
    )
    parser.add_argument(
        "target",
        nargs="?",
        type=Path,
        default=DEFAULT_TARGET,
        help=f"normalized OpenAPI YAML (default: {DEFAULT_TARGET})",
    )
    return parser.parse_args()


def main() -> None:
    """Run the OpenAPI normalization command."""

    args = parse_args()
    rewritten = normalize(args.source, args.target)
    print(
        f"Normalized {len(SCHEMA_RENAMES)} schemas and rewrote "
        f"{rewritten} references: {args.target}"
    )


if __name__ == "__main__":
    main()
