#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Safe Reproducibility Demo — Syntactic Format Check on 100% Synthetic Data.

Purpose (Ethics & Zero-PII Policy):
Demonstrates the structural check rules referenced in the case study WITHOUT
downloading, storing, or processing any leaked personal data (EV-02):
  1. 16-digit NIK syntactic structure check based on Article 31(1)-(3) of
     Government Regulation (PP) No. 40/2019 (6-digit region code + 6-digit
     DDMMYY birth date [+40 on day for females] + 4-digit serial).
  2. Mobile Network Destination Code (NDC) prefix lookup based on public
     national numbering allocations (Permenkominfo No. 14/2018).

Forensic Inference Boundary:
Passing a 16-digit syntax check or public NDC prefix lookup ONLY confirms
structural conformity; it NEVER proves real civil identity in SIAK or
establishes the origin server of a data leak.
"""

SYNTHETIC_RECORDS = [
    {"id": "SYN-01", "nik": "3171010101900001", "msisdn": "081200000001", "operator": "Telkomsel"},
    {"id": "SYN-02", "nik": "3273025508950002", "msisdn": "085700000002", "operator": "Indosat"},
    {"id": "SYN-03", "nik": "9900999913990000", "msisdn": "081800000003", "operator": "XL"},
]

PUBLIC_NDC_MAP = {
    "0811": "Telkomsel", "0812": "Telkomsel", "0813": "Telkomsel", "0821": "Telkomsel",
    "0815": "Indosat",   "0816": "Indosat",   "0857": "Indosat",   "0858": "Indosat",
    "0817": "XL",        "0818": "XL",        "0819": "XL",        "0878": "XL",
    "0881": "Smartfren", "0882": "Smartfren", "0888": "Smartfren",
}

VALID_PROVINCE_CODES = {
    "11","12","13","14","15","16","17","18","19","21",
    "31","32","33","34","35","36","51","52","53",
    "61","62","63","64","65","71","72","73","74","75","76",
    "81","82","91","92","93","94","95","96"
}


def check_nik_structure_pp40_2019(nik: str) -> tuple[bool, str]:
    if len(nik) != 16 or not nik.isdigit():
        return False, "Not 16 numeric digits"
    prov = nik[0:2]
    day_raw = int(nik[6:8])
    month = int(nik[8:10])
    serial = nik[12:16]
    day = day_raw - 40 if day_raw > 40 else day_raw
    if prov not in VALID_PROVINCE_CODES:
        return False, f"Unknown province prefix ({prov})"
    if not (1 <= day <= 31 and 1 <= month <= 12):
        return False, f"Out-of-range DDMM ({day_raw:02d}/{month:02d})"
    if serial == "0000":
        return False, "Zero serial segment"
    gender_note = "female (+40 offset)" if day_raw > 40 else "male"
    return True, f"Conforms to 16-digit syntax ({gender_note}); NOT proof of real SIAK identity"


def check_ndc_prefix(msisdn: str, claimed_operator: str) -> tuple[bool, str]:
    prefix = msisdn[:4]
    mapped = PUBLIC_NDC_MAP.get(prefix, "Unknown")
    ok = mapped.lower() == claimed_operator.lower()
    return ok, f"Prefix {prefix} -> {mapped} (public NDC table; NOT proof of breach source)"


if __name__ == "__main__":
    print("=== Synthetic Structure Check Demo (Zero-PII) ===")
    for rec in SYNTHETIC_RECORDS:
        nik_ok, nik_msg = check_nik_structure_pp40_2019(rec["nik"])
        ndc_ok, ndc_msg = check_ndc_prefix(rec["msisdn"], rec["operator"])
        print(f"[{rec['id']}] NIK_SYNTAX={nik_ok} ({nik_msg}) | NDC_MATCH={ndc_ok} ({ndc_msg})")
