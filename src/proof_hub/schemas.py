"""Typed schemas and strict validation for the 12-Domain Technical Proof Dossier."""

from __future__ import annotations

from dataclasses import dataclass, field
import json
from pathlib import Path
from typing import Any

VALID_ROLES: frozenset[str] = frozenset({"AI", "ML", "FDE", "Gen AI", "SWE"})


@dataclass(frozen=True)
class LiveServiceProof:
    """A live deployed service and its verifiable HTTP/WebSocket endpoints."""

    name: str
    base_url: str
    endpoints: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class PublicRepoRef:
    """Reference to a public Pull Request (PR)-proof open-source repository."""

    name: str
    url: str
    merged_prs: int
    purpose: str
    pr_urls: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class DomainProof:
    """One verifiable engineering domain in the Technical Proof Dossier."""

    number: int
    id: str
    title: str
    role_tracks: tuple[str, ...]
    jd_requirement: str
    recruiter_summary: str
    live_services: tuple[LiveServiceProof, ...]
    verified_metrics: str
    public_pr_repos: tuple[str, ...]
    honest_scope_note: str


@dataclass(frozen=True)
class TechnicalProofDossier:
    """Top-level container for the complete 12-domain Technical Proof Dossier."""

    owner: str
    portfolio_url: str
    platform_url: str
    sprint_board_url: str
    version: str
    domains: tuple[DomainProof, ...]
    public_utility_repos: tuple[PublicRepoRef, ...]


def _require_non_empty(value: Any, field_name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} must be a non-empty string")
    return value.strip()


def _require_https(url: str, field_name: str) -> str:
    cleaned = _require_non_empty(url, field_name)
    if not cleaned.startswith("https://"):
        raise ValueError(f"{field_name} must start with https://, got {cleaned!r}")
    return cleaned


def validate_domain(raw: dict[str, Any]) -> DomainProof:
    """Parse and strictly validate a single domain proof record."""
    number = raw.get("number")
    if isinstance(number, bool) or not isinstance(number, int) or number < 1:
        raise ValueError(f"domain.number must be a positive integer, got {number!r}")

    domain_id = _require_non_empty(raw.get("id"), f"domain[{number}].id")
    title = _require_non_empty(raw.get("title"), f"domain[{number}].title")
    jd_req = _require_non_empty(raw.get("jd_requirement"), f"domain[{number}].jd_requirement")
    summary = _require_non_empty(raw.get("recruiter_summary"), f"domain[{number}].recruiter_summary")
    metrics = _require_non_empty(raw.get("verified_metrics"), f"domain[{number}].verified_metrics")
    scope = _require_non_empty(raw.get("honest_scope_note"), f"domain[{number}].honest_scope_note")

    roles_raw = raw.get("role_tracks")
    if not isinstance(roles_raw, list) or not roles_raw:
        raise ValueError(f"domain[{number}].role_tracks must be a non-empty list")
    roles: list[str] = []
    for role in roles_raw:
        r = _require_non_empty(role, f"domain[{number}].role_tracks[]")
        if r not in VALID_ROLES:
            raise ValueError(f"Invalid role track {r!r}; expected one of {sorted(VALID_ROLES)}")
        if r not in roles:
            roles.append(r)

    services_raw = raw.get("live_services")
    if not isinstance(services_raw, list) or not services_raw:
        raise ValueError(f"domain[{number}].live_services must be a non-empty list")
    services: list[LiveServiceProof] = []
    for idx, svc in enumerate(services_raw):
        if not isinstance(svc, dict):
            raise ValueError(f"domain[{number}].live_services[{idx}] must be an object")
        s_name = _require_non_empty(svc.get("name"), f"domain[{number}].live_services[{idx}].name")
        s_url = _require_https(svc.get("base_url", ""), f"domain[{number}].live_services[{idx}].base_url")
        eps_raw = svc.get("endpoints", [])
        if not isinstance(eps_raw, list):
            raise ValueError(f"domain[{number}].live_services[{idx}].endpoints must be a list")
        eps = tuple(_require_non_empty(ep, f"domain[{number}].endpoint") for ep in eps_raw)
        services.append(LiveServiceProof(name=s_name, base_url=s_url, endpoints=eps))

    repos_raw = raw.get("public_pr_repos", [])
    if not isinstance(repos_raw, list):
        raise ValueError(f"domain[{number}].public_pr_repos must be a list")
    pr_repos = tuple(_require_https(u, f"domain[{number}].public_pr_repos[]") for u in repos_raw)

    return DomainProof(
        number=number,
        id=domain_id,
        title=title,
        role_tracks=tuple(roles),
        jd_requirement=jd_req,
        recruiter_summary=summary,
        live_services=tuple(services),
        verified_metrics=metrics,
        public_pr_repos=pr_repos,
        honest_scope_note=scope,
    )


def validate_dossier(raw: dict[str, Any]) -> TechnicalProofDossier:
    """Parse and strictly validate the complete Technical Proof Dossier."""
    if not isinstance(raw, dict):
        raise ValueError("Dossier payload must be a JSON object")

    owner = _require_non_empty(raw.get("owner"), "owner")
    portfolio_url = _require_https(raw.get("portfolio_url", ""), "portfolio_url")
    platform_url = _require_https(raw.get("platform_url", ""), "platform_url")
    sprint_board_url = _require_https(raw.get("sprint_board_url", ""), "sprint_board_url")
    version = _require_non_empty(raw.get("version"), "version")

    domains_raw = raw.get("domains")
    if not isinstance(domains_raw, list) or not domains_raw:
        raise ValueError("domains must be a non-empty list")
    domains = tuple(validate_domain(item) for item in domains_raw)

    seen_numbers: set[int] = set()
    seen_ids: set[str] = set()
    for d in domains:
        if d.number in seen_numbers:
            raise ValueError(f"Duplicate domain number: {d.number}")
        if d.id in seen_ids:
            raise ValueError(f"Duplicate domain id: {d.id}")
        seen_numbers.add(d.number)
        seen_ids.add(d.id)

    repos_raw = raw.get("public_utility_repos", [])
    if not isinstance(repos_raw, list) or not repos_raw:
        raise ValueError("public_utility_repos must be a non-empty list")
    utility_repos: list[PublicRepoRef] = []
    for idx, repo in enumerate(repos_raw):
        if not isinstance(repo, dict):
            raise ValueError(f"public_utility_repos[{idx}] must be an object")
        r_name = _require_non_empty(repo.get("name"), f"public_utility_repos[{idx}].name")
        r_url = _require_https(repo.get("url", ""), f"public_utility_repos[{idx}].url")
        merged = repo.get("merged_prs")
        if isinstance(merged, bool) or not isinstance(merged, int) or merged < 1:
            raise ValueError(f"public_utility_repos[{idx}].merged_prs must be a positive int")
        purpose = _require_non_empty(repo.get("purpose"), f"public_utility_repos[{idx}].purpose")
        pr_urls_raw = repo.get("pr_urls", [])
        if not isinstance(pr_urls_raw, list):
            raise ValueError(f"public_utility_repos[{idx}].pr_urls must be a list")
        pr_urls = tuple(_require_https(u, f"public_utility_repos[{idx}].pr_urls[]") for u in pr_urls_raw)
        utility_repos.append(
            PublicRepoRef(name=r_name, url=r_url, merged_prs=merged, purpose=purpose, pr_urls=pr_urls)
        )

    return TechnicalProofDossier(
        owner=owner,
        portfolio_url=portfolio_url,
        platform_url=platform_url,
        sprint_board_url=sprint_board_url,
        version=version,
        domains=domains,
        public_utility_repos=tuple(utility_repos),
    )


def default_dossier_path() -> Path:
    """Return the repository's default Technical Proof Dossier JSON path."""
    return Path(__file__).resolve().parents[2] / "data" / "technical_proof_dossier.json"


def load_dossier(path: Path | str | None = None) -> TechnicalProofDossier:
    """Load and validate the Technical Proof Dossier JSON file."""
    target = Path(path) if path is not None else default_dossier_path()
    payload = json.loads(target.read_text(encoding="utf-8"))
    return validate_dossier(payload)
