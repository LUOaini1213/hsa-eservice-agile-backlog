"""Shared loaders for the backlog, the feature files and the review's issue list."""
from __future__ import annotations

import csv
import pathlib
from dataclasses import dataclass, field

import yaml
from gherkin.parser import Parser
from gherkin.pickles.compiler import Compiler

ROOT = pathlib.Path(__file__).resolve().parents[1]
STORIES = ROOT / "backlog" / "stories.yaml"
FEATURES = ROOT / "features"
ISSUES = ROOT / "reference" / "issues.csv"


def load_backlog(path: pathlib.Path = STORIES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def load_issue_ids(path: pathlib.Path = ISSUES) -> set[str]:
    with open(path, encoding="utf-8", newline="") as fh:
        return {row["id"] for row in csv.DictReader(fh)}


@dataclass
class Scenario:
    file: str
    name: str
    line: int
    tags: set[str]          # own tags plus the feature's tags
    executions: int          # 1, or the number of Examples rows for an outline
    steps: list[str] = field(default_factory=list)

    @property
    def stories(self) -> list[str]:
        return sorted(t[1:] for t in self.tags if t.startswith("@S-"))

    @property
    def executable(self) -> bool:
        return "@executable" in self.tags


def load_features(root: pathlib.Path = FEATURES) -> list[Scenario]:
    """Parse every .feature file with the official Gherkin parser.

    Raises gherkin's CompositeParserException on a syntax error, which is how
    CI's "Gherkin parse" check fails.
    """
    out: list[Scenario] = []
    for path in sorted(root.rglob("*.feature")):
        rel = path.relative_to(ROOT).as_posix()
        doc = Parser().parse(path.read_text(encoding="utf-8"))
        doc["uri"] = rel
        feature = doc.get("feature")
        if not feature:
            raise ValueError(f"{rel}: no Feature")
        pickles = Compiler().compile(doc)
        ftags = {t["name"] for t in feature.get("tags", [])}
        for child in feature["children"]:
            sc = child.get("scenario")
            if not sc:
                continue
            if not sc["steps"]:
                raise ValueError(f"{rel}:{sc['location']['line']}: scenario '{sc['name']}' has no steps")
            n = sum(1 for p in pickles if sc["id"] in p["astNodeIds"])
            out.append(Scenario(
                file=rel,
                name=sc["name"],
                line=sc["location"]["line"],
                tags=ftags | {t["name"] for t in sc.get("tags", [])},
                executions=n,
                steps=[s["keyword"].strip() + " " + s["text"] for s in sc["steps"]],
            ))
    return out
