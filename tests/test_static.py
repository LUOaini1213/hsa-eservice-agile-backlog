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


def test_issue_log_is_the_pinned_copy():
    text = (ROOT / "reference" / "SOURCE.md").read_text(encoding="utf-8")
    (digest,) = re.findall(r"`([0-9a-f]{64})` \| `issues\.csv`", text)
    assert hashlib.sha256((ROOT / "reference" / "issues.csv").read_bytes()).hexdigest() == digest


def test_every_copy_names_the_same_review_commit():
    """The prototype, the issue log and the backlog must come from one commit of the review."""
    named = {f: re.findall(r"`([0-9a-f]{40})`", (ROOT / f / "SOURCE.md").read_text(encoding="utf-8")) for f in ("prototype", "reference")}
    commit = load_backlog()["meta"]["source_review_commit"]
    assert named == {"prototype": [commit], "reference": [commit]}
    assert f"commit {commit[:7]})" in (ROOT / "backlog" / "stories.yaml").read_text(encoding="utf-8")


def test_no_claim_of_real_delivery():
    """The package must not read as if sprints, workshops or HSA involvement happened."""
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    for phrase in ["not commissioned by, affiliated with or endorsed by", "forecast", "No workshop"]:
        assert phrase.lower() in text.lower(), phrase
