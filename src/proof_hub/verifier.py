"""Dossier completeness verifier, branding/privacy invariant checks, and Markdown matrix renderer."""

from __future__ import annotations

from dataclasses import dataclass
import re

from proof_hub.schemas import VALID_ROLES, DomainProof, TechnicalProofDossier

FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("snippets", re.compile(r"\bsnippets?\b", re.IGNORECASE)),
    ("Grok", re.compile(r"\bgrok(?:[-_\s]?bot|[-_\s]?4\.[0-9]+)?\b", re.IGNORECASE)),
    ("xAI", re.compile(r"\bxai\b", re.IGNORECASE)),
    ("OpenAI", re.compile(r"\bopenai\b", re.IGNORECASE)),
    ("Poulina", re.compile(r"\bpoulina\b", re.IGNORECASE)),
    ("AI assistant", re.compile(r"\bai\s+assistants?\b", re.IGNORECASE)),
)


@dataclass(frozen=True)
class VerificationResult:
    """Structured result of verifying a Technical Proof Dossier."""

    passed: bool
    domain_count: int
    utility_repo_count: int
    total_utility_prs: int
    errors: tuple[str, ...]


def verify_text_invariants(text: str, label: str = "text") -> list[str]:
    """Check that public documentation and catalog text contain zero forbidden terms."""
    issues: list[str] = []
    for name, pattern in FORBIDDEN_PATTERNS:
        if pattern.search(text):
            issues.append(f"{label} contains forbidden term '{name}'")
    return issues


def verify_dossier(dossier: TechnicalProofDossier) -> VerificationResult:
    """Verify 12-domain completeness, honest scope notes, and branding/privacy invariants."""
    errors: list[str] = []

    if len(dossier.domains) != 12:
        errors.append(f"Expected 12 domains, found {len(dossier.domains)}")

    expected_numbers = list(range(1, 13))
    actual_numbers = [d.number for d in dossier.domains]
    if actual_numbers != expected_numbers:
        errors.append(f"Domain numbers must be {expected_numbers}, got {actual_numbers}")

    if len(dossier.public_utility_repos) < 4:
        errors.append(
            f"Expected at least 4 public utility repos, found {len(dossier.public_utility_repos)}"
        )

    for repo in dossier.public_utility_repos:
        errors.extend(verify_text_invariants(repo.purpose, f"repo[{repo.name}].purpose"))
        if repo.merged_prs < 4:
            errors.append(f"repo[{repo.name}] must have at least 4 merged PRs")

    for domain in dossier.domains:
        blob = " ".join(
            [
                domain.title,
                domain.jd_requirement,
                domain.recruiter_summary,
                domain.verified_metrics,
                domain.honest_scope_note,
            ]
        )
        errors.extend(verify_text_invariants(blob, f"domain[{domain.number}:{domain.id}]"))

    return VerificationResult(
        passed=not errors,
        domain_count=len(dossier.domains),
        utility_repo_count=len(dossier.public_utility_repos),
        total_utility_prs=sum(r.merged_prs for r in dossier.public_utility_repos),
        errors=tuple(errors),
    )


def filter_by_role(dossier: TechnicalProofDossier, role: str = "All") -> tuple[DomainProof, ...]:
    """Return all domains matching a target role track (or all 12 for 'All')."""
    normalized = role.strip()
    if normalized.lower() == "all":
        return dossier.domains
    if normalized not in VALID_ROLES:
        raise ValueError(f"Unknown role {role!r}; choose 'All' or one of {sorted(VALID_ROLES)}")
    return tuple(d for d in dossier.domains if normalized in d.role_tracks)


def render_markdown_matrix(dossier: TechnicalProofDossier, role: str = "All") -> str:
    """Render Cole's recruiter-ready Technical Proof Dossier Markdown matrix."""
    selected = filter_by_role(dossier, role)
    lines = [
        f"### Technical Proof Dossier Matrix ({role} — {len(selected)} Domains)",
        "",
        "| # | Domain & Role Tracks | Plain-English Recruiter Summary | Live URL & Verification Endpoints | Verified Metric / Test Count | Public PR-Proof Repo & Scope Note |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for d in selected:
        roles_str = ", ".join(d.role_tracks)
        svc_parts: list[str] = []
        for svc in d.live_services:
            ep_str = ", ".join(f"`{ep}`" for ep in svc.endpoints) if svc.endpoints else ""
            if ep_str:
                svc_parts.append(f"[{svc.name}]({svc.base_url}) ({ep_str})")
            else:
                svc_parts.append(f"[{svc.name}]({svc.base_url})")
        live_cell = "<br>".join(svc_parts)

        repo_links = ", ".join(
            f"[{url.rstrip('/').split('/')[-1]}]({url})" for url in d.public_pr_repos
        )
        repo_cell = f"{repo_links}<br>*Scope:* {d.honest_scope_note}"

        lines.append(
            f"| {d.number} | **{d.title}**<br>`{roles_str}` | {d.recruiter_summary} | {live_cell} | {d.verified_metrics} | {repo_cell} |"
        )
    return "\n".join(lines)
