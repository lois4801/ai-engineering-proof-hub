"""Initial smoke test for package scaffold."""

import proof_hub


def test_version_is_defined() -> None:
    assert isinstance(proof_hub.__version__, str)
    assert proof_hub.__version__ == "0.1.0"
