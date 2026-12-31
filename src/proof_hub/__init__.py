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

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "VALID_ROLES",
    "DomainProof",
    "LiveServiceProof",
    "PublicRepoRef",
    "TechnicalProofDossier",
    "default_dossier_path",
    "load_dossier",
    "validate_domain",
    "validate_dossier",
]
