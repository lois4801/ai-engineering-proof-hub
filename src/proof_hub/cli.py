"""Command-Line Interface (CLI) for verifying and rendering the Technical Proof Dossier."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Sequence

from proof_hub.schemas import load_dossier
from proof_hub.verifier import (
    render_markdown_matrix,
    verify_dossier,
    verify_text_invariants,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="proof-hub",
        description="Verify and render Jay Lois's 12-Domain AI Engineering Technical Proof Dossier.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    verify_cmd = sub.add_parser("verify", help="Validate 12-domain completeness and invariants.")
    verify_cmd.add_argument("--dossier", type=Path, default=None, help="Optional path to dossier JSON.")
    verify_cmd.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")
    verify_cmd.add_argument(
        "--check-readme",
        type=Path,
        default=None,
        help="Optional README.md path to check against branding/privacy invariants.",
    )

    matrix_cmd = sub.add_parser("matrix", help="Render role-filtered Markdown proof matrix.")
    matrix_cmd.add_argument("--role", default="All", help="Role filter: All, AI, ML, FDE, Gen AI, SWE.")
    matrix_cmd.add_argument("--dossier", type=Path, default=None, help="Optional path to dossier JSON.")

    summary_cmd = sub.add_parser("summary", help="Print executive dossier counts.")
    summary_cmd.add_argument("--dossier", type=Path, default=None, help="Optional path to dossier JSON.")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    dossier = load_dossier(args.dossier)

    if args.command == "verify":
        result = verify_dossier(dossier)
        errors = list(result.errors)
        if args.check_readme is not None:
            readme_text = args.check_readme.read_text(encoding="utf-8")
            errors.extend(verify_text_invariants(readme_text, str(args.check_readme)))
        passed = not errors
        payload = {
            "passed": passed,
            "domain_count": result.domain_count,
            "utility_repo_count": result.utility_repo_count,
            "total_utility_prs": result.total_utility_prs,
            "errors": errors,
        }
        if args.as_json:
            print(json.dumps(payload, indent=2))
        else:
            status = "PASS" if passed else "FAIL"
            print(
                f"[{status}] Technical Proof Dossier: {result.domain_count}/12 domains, "
                f"{result.utility_repo_count} utility repos ({result.total_utility_prs} merged PRs)"
            )
            for err in errors:
                print(f"  - {err}", file=sys.stderr)
        return 0 if passed else 2

    if args.command == "matrix":
        print(render_markdown_matrix(dossier, role=args.role))
        return 0

    if args.command == "summary":
        print(
            f"Owner: {dossier.owner} | Version: {dossier.version} | "
            f"Domains: {len(dossier.domains)} | Utility Repos: {len(dossier.public_utility_repos)} "
            f"({sum(r.merged_prs for r in dossier.public_utility_repos)} merged PRs)"
        )
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
