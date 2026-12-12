# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-12-12
 Modified: 2026-12-12
 File: PythonTools/system/env/distro.py
 Version: 1.0.0
 Description: Module description here
"""

def resolve_distro(
    family: str,
    flavor_id: str,
    id_like: str,
    distros: dict,
) -> tuple[str, dict]:
    family_block = distros.get(family)
    if not isinstance(family_block, dict):
        raise RuntimeError(
            f"No distro configuration exists for OS family '{family}'."
        )

    # Direct match
    distro_key: str | None = None
    if flavor_id in family_block:
        distro_key = flavor_id
    else:
        distro_key = next(
            (token for token in id_like.split() if token in family_block),
            None,
        )

    if distro_key is None and "default" in family_block:
        distro_key = "default"

    if distro_key is None:
        raise RuntimeError(
            f"Unsupported distribution: {flavor_id}"
        )

    distro = family_block.get(distro_key)

    if not isinstance(distro, dict):
        raise RuntimeError(
            f"Invalid distro configuration: {distro_key}"
        )

    return distro_key, distro

