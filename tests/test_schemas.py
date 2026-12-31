"""Unit tests for the 12-Domain Technical Proof Dossier schema and catalog."""

from __future__ import annotations

import pytest

from proof_hub.schemas import (
    VALID_ROLES,
    load_dossier,
    validate_domain,
    validate_dossier,
)


def test_default_dossier_loads_all_12_domains() -> None:
    dossier = load_dossier()
    assert dossier.owner == "Jay Lois"
    assert len(dossier.domains) == 12
    assert [d.number for d in dossier.domains] == list(range(1, 13))
    assert len(dossier.public_utility_repos) == 4
    assert sum(r.merged_prs for r in dossier.public_utility_repos) == 16


def test_all_domains_have_valid_roles_and_https_urls() -> None:
    dossier = load_dossier()
    for domain in dossier.domains:
        assert domain.role_tracks
        assert set(domain.role_tracks).issubset(VALID_ROLES)
        assert domain.live_services
        for svc in domain.live_services:
            assert svc.base_url.startswith("https://")
        assert domain.honest_scope_note


def test_rejects_boolean_domain_number() -> None:
    with pytest.raises(ValueError, match="positive integer"):
        validate_domain({"number": True})


def test_rejects_non_https_url() -> None:
    with pytest.raises(ValueError, match="https://"):
        validate_domain(
            {
                "number": 1,
                "id": "demo",
                "title": "Demo",
                "role_tracks": ["AI"],
                "jd_requirement": "Req",
                "recruiter_summary": "Summary",
                "live_services": [{"name": "App", "base_url": "http://insecure.example.com"}],
                "verified_metrics": "10/10 tests",
                "honest_scope_note": "Demo only",
            }
        )


def test_rejects_duplicate_domain_numbers() -> None:
    base = {
        "number": 1,
        "id": "d1",
        "title": "D1",
        "role_tracks": ["AI"],
        "jd_requirement": "Req",
        "recruiter_summary": "Summary",
        "live_services": [{"name": "App", "base_url": "https://example.com"}],
        "verified_metrics": "10/10",
        "honest_scope_note": "Note",
    }
    dup = dict(base, id="d2")
    with pytest.raises(ValueError, match="Duplicate domain number"):
        validate_dossier(
            {
                "owner": "Jay Lois",
                "portfolio_url": "https://engrjaylois.lodeeka.com",
                "platform_url": "https://lodeeka.com/",
                "sprint_board_url": "https://app.notion.com/p/example",
                "version": "1.0",
                "domains": [base, dup],
                "public_utility_repos": [
                    {
                        "name": "repo",
                        "url": "https://github.com/lois4801/repo",
                        "merged_prs": 4,
                        "purpose": "Test",
                    }
                ],
            }
        )
