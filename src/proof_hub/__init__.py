"""AI Engineering Technical Proof Hub package."""

from proof_hub.schemas import (
    VALID_ROLES,
    DomainProof,
    LiveServiceProof,
    PublicRepoRef,
    TechnicalProofDossier,
    default_dossier_path,
    load_dossier,
    validate_domain,
    validate_dossier,
)
from proof_hub.verifier import (
    VerificationResult,
    filter_by_role,
    render_markdown_matrix,
    verify_dossier,
    verify_text_invariants,
)

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "VALID_ROLES",
    "DomainProof",
    "LiveServiceProof",
    "PublicRepoRef",
    "TechnicalProofDossier",
    "VerificationResult",
    "default_dossier_path",
    "filter_by_role",
    "load_dossier",
    "render_markdown_matrix",
    "validate_domain",
    "validate_dossier",
    "verify_dossier",
    "verify_text_invariants",
]
