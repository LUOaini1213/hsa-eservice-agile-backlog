"""Fast checks that run with the acceptance tests."""
import hashlib
import re

from tools_path import ROOT  # noqa: F401  (adds tools/ to sys.path)
from backlog import load_backlog


def test_prototype_is_the_pinned_copy():
    listed = re.findall(r"`([0-9a-f]{64})` \| `([\w.]+)`", (ROOT / "prototype" / "SOURCE.md").read_text(encoding="utf-8"))
    assert len(listed) == 4
    for digest, name in listed:
        assert hashlib.sha256((ROOT / "prototype" / name).read_bytes()).hexdigest() == digest, name


def test_no_claim_of_real_delivery():
    """The package must not read as if sprints, workshops or HSA involvement happened."""
    data = load_backlog()
    assert data["meta"]["source_review_commit"].startswith("e55ecbc")
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    for phrase in ["not commissioned by, affiliated with or endorsed by", "forecast", "No workshop"]:
        assert phrase.lower() in text.lower(), phrase
