"""Deterministic generator for Module 09 synthetic corporate, UBO, financials & sanctions datasets."""

from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def main() -> int:
    (BASE / "synthetic_corporates.json").write_text(
        json.dumps(
            {
                "entities": [
                    {
                        "legal_name": "Meridian Freight Solutions Ltd.",
                        "jurisdiction": "gb",
                        "company_number": "10948211",
                        "status": "active",
                        "lei": "5493001KJTIIGC8Y1R12",
                        "registered_address": "100 Corporate Way Suite 400, London",
                    },
                    {
                        "legal_name": "Meridian Freight Solutions Limited",
                        "jurisdiction": "us_de",
                        "company_number": "8891204",
                        "status": "active",
                        "registered_address": "100 Corporate Way Suite 400, Delaware",
                    },
                    {
                        "legal_name": "Harbor Cloud Logistics LLC",
                        "jurisdiction": "us_de",
                        "company_number": "9011223",
                        "status": "active",
                        "registered_address": "100 Corporate Way Suite 400, London",
                    },
                    {
                        "legal_name": "Civic Timber Trading Inc.",
                        "jurisdiction": "ca",
                        "company_number": "445510",
                        "status": "dissolved",
                        "registered_address": "100 Corporate Way Suite 400, London",
                    },
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    (BASE / "synthetic_ownership.json").write_text(
        json.dumps(
            {
                "edges": [
                    {
                        "owner": "Elena Vance (Person A)",
                        "owner_type": "natural_person",
                        "owned": "Northcrest Holdings LLC",
                        "share_pct": 60.0,
                    },
                    {
                        "owner": "Northcrest Holdings LLC",
                        "owner_type": "company",
                        "owned": "Target Operating Vendor",
                        "share_pct": 50.0,
                    },
                    {
                        "owner": "Elena Vance (Person A)",
                        "owner_type": "natural_person",
                        "owned": "Target Operating Vendor",
                        "share_pct": 10.0,
                    },
                    {
                        "owner": "Joint Venture Partner Corp",
                        "owner_type": "company",
                        "owned": "Target Operating Vendor",
                        "share_pct": 40.0,
                    },
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    (BASE / "synthetic_financials.json").write_text(
        json.dumps(
            {
                "periods": [
                    {
                        "entity": "Harbor Freight Test Corp",
                        "fiscal_year": 2025,
                        "current_assets": 2200,
                        "inventory": 500,
                        "current_liabilities": 1400,
                        "total_liabilities": 2100,
                        "total_equity": 1900,
                        "revenue": 4800,
                        "operating_income": 520,
                        "net_income": 380,
                        "operating_cash_flow": 410,
                        "top_customer_revenue_pct": 18.0,
                        "material_related_party_notes": False,
                    },
                    {
                        "entity": "Harbor Freight Test Corp",
                        "fiscal_year": 2026,
                        "current_assets": 1800,
                        "inventory": 600,
                        "current_liabilities": 2000,
                        "total_liabilities": 4500,
                        "total_equity": 1500,
                        "revenue": 5000,
                        "operating_income": 510,
                        "net_income": 400,
                        "operating_cash_flow": -120,
                        "top_customer_revenue_pct": 62.0,
                        "material_related_party_notes": True,
                    },
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    (BASE / "synthetic_sanctions.json").write_text(
        json.dumps(
            {
                "watchlist": [
                    {
                        "name": "Meridian Freight LLC",
                        "jurisdiction": "zz_test",
                        "company_number": "SIM-99881",
                        "list_source": "Synthetic Watchlist Collisions",
                    }
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    (BASE / "synthetic_procurement.json").write_text(
        json.dumps(
            {
                "awards": [
                    {
                        "contract_id": "OCDS-DOC-2026-01",
                        "buyer": "Municipal Infrastructure Dept",
                        "supplier_name": "Meridian Freight Solutions Ltd.",
                        "jurisdiction": "gb",
                        "company_number": "10948211",
                        "amount_usd": 1450000,
                        "procedure": "open_competitive",
                        "award_date": "2026-05-14",
                    }
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print("[OK] Generated Module 09 synthetic corporate datasets cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
