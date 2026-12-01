# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-07-12
 Modified: 2026-12-01
 File: PythonTools/certs/models.py
 Version: 1.0.0
 Description: Date Class Definitions
 
"""
from typing import TypedDict

TLS_VERSIONS = ["TLSv1", "TLSv1.1", "TLSv1.2", "TLSv1.3"]
TLS_ORDER = {
    "TLSv1": 1,
    "TLSv1.1": 2,
    "TLSv1.2": 3,
    "TLSv1.3": 4,
}
# -----------------------------
# Enforcement Results Class
# ----------------------------
class EnforcementResults(TypedDict):
    # Policy rules
    min_tls: bool | None
    require_tls: bool | None
    require_cipher: bool | None
    forbid_cipher: bool | None
    require_aead: bool | None
    forbid_cbc: bool | None
    forbid_rc4: bool | None
    enforce_san: bool | None
    issuer: bool | None
    sigalg: bool | None
    min_rsa: bool | None
    require_curve: bool | None
    require_wildcard: bool | None
    forbid_wildcard: bool | None
    require_ocsp: bool | None
    forbid_ocsp: bool | None
    ocsp_status: bool | None

    # Monitoring rules
    self_signed: bool | None
    chain_valid: bool | None
    hostname_match: bool | None
    san_present: bool | None
    expiration: bool | str | None  # "warning" allowed
    ocsp: bool | None

    # Shared
    errors: list[str]

