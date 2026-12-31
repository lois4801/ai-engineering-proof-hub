"""Unit tests for dossier verifier, privacy/branding invariants, and CLI."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from proof_hub.cli import main
from proof_hub.schemas import VALID_ROLES, load_dossier
from proof_hub.verifier import (
    filter_by_role,
    render_markdown_matrix,
    verify_dossier,
    verify_text_invariants,
)


def test_default_dossier_passes_full_verification() -> None:
    dossier = load_dossier()
    result = verify_dossier(dossier)
    assert result.passed is True
    assert result.domain_count == 12
    assert result.utility_repo_count == 4
    assert result.total_utility_prs == 16
    assert result.errors == ()


def test_forbidden_terms_are_flagged() -> None:
    for sample in ["code snippets here", "powered by OpenAI", "built with Grok Bot", "legacy Poulina"]:
        issues = verify_text_invariants(sample, "sample")
        assert issues, f"Expected forbidden term to be flagged in: {sample}"


def test_role_filtering_covers_every_valid_role() -> None:
    dossier = load_dossier()
    assert len(filter_by_role(dossier, "All")) == 12
    for role in sorted(VALID_ROLES):
        matched = filter_by_role(dossier, role)
        assert len(matched) >= 2
        assert all(role in d.role_tracks for d in matched)


def test_unknown_role_raises_value_error() -> None:
    dossier = load_dossier()
    with pytest.raises(ValueError, match="Unknown role"):
        filter_by_role(dossier, "DevOps")


def test_render_markdown_matrix_contains_all_domains_and_scope_notes() -> None:
    dossier = load_dossier()
    md = render_markdown_matrix(dossier, "All")
    assert "| 1 |" in md
    assert "| 12 |" in md
    assert "*Scope:*" in md
    assert verify_text_invariants(md, "rendered_matrix") == []


def test_cli_verify_json_and_readme_check(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    clean_readme = tmp_path / "CLEAN.md"
    clean_readme.write_text("# Technical Proof Dossier\nVerified engineering work.", encoding="utf-8")
    code = main(["verify", "--json", "--check-readme", str(clean_readme)])
    assert code == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["passed"] is True
    assert payload["domain_count"] == 12


def test_cli_verify_fails_on_forbidden_readme_term(tmp_path: Path) -> None:
    bad_readme = tmp_path / "BAD.md"
    bad_readme.write_text("Contains forbidden snippets word.", encoding="utf-8")
    code = main(["verify", "--check-readme", str(bad_readme)])
    assert code == 2


def test_cli_matrix_and_summary(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["matrix", "--role", "ML"]) == 0
    out = capsys.readouterr().out
    assert "Locentra AI" in out

    assert main(["summary"]) == 0
    summary_out = capsys.readouterr().out
    assert "Domains: 12" in summary_out


def test_repository_readme_passes_invariants_and_embeds_all_gifs() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    readme_path = repo_root / "README.md"
    text = readme_path.read_text(encoding="utf-8")
    assert verify_text_invariants(text, "README.md") == []
    for gif in (
        "assets/lodeeka-ecosystem-flow.gif",
        "assets/agile-scrum-pr-workflow.gif",
        "assets/recruiter-proof-decision-tree.gif",
    ):
        assert gif in text
        assert (repo_root / gif).is_file()
    for repo in (
        "eval-metrics-lite",
        "pii-redaction-kit",
        "prompt-guard-lite",
        "sla-escalation-kit",
    ):
        assert repo in text
