"""Generate reviewable test cases and export JSON, CSV and Pytest stubs."""
import argparse
import csv
import json
from pathlib import Path
from typing import Literal
from pydantic import BaseModel, Field
from llm import model_json

class Case(BaseModel):
    id: str
    scenario: str
    preconditions: str
    steps: list[str]
    expected: str
    priority: Literal["High","Medium","Low"]
    kind: Literal["positive","negative","boundary","edge"]

class Cases(BaseModel):
    cases: list[Case] = Field(min_length=1)

def generate(requirement):
    if not requirement.strip():
        raise ValueError("A requirement is required")
    raw = model_json("Generate test cases as {cases:[{id,scenario,preconditions,steps:[string],expected,priority:High|Medium|Low,kind:positive|negative|boundary|edge}]}.", {"requirement":requirement})
    if raw is not None:
        return Cases.model_validate(raw), "model"
    scenarios = [
        ("positive","Submit valid input","The operation succeeds","High"),
        ("negative","Submit invalid input","A validation message is shown","High"),
        ("boundary","Submit the minimum permitted value","The minimum is handled according to the requirement","Medium"),
        ("edge","Submit an empty value","The empty value is handled according to the requirement","Medium")]
    return Cases(cases=[Case(id=f"TC-{i:03}",scenario=s,preconditions=requirement,steps=[s],expected=e,priority=p,kind=k)
                        for i,(k,s,e,p) in enumerate(scenarios,1)]), "local templates"

def export(cases, folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder/"cases.json").write_text(cases.model_dump_json(indent=2), encoding="utf-8")
    with (folder/"cases.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(Case.model_fields))
        writer.writeheader()
        for case in cases.cases:
            row = case.model_dump()
            row["steps"] = " | ".join(row["steps"])
            writer.writerow(row)
    lines = ["import pytest", "", "# Implement the application-specific assertions."]
    for i, case in enumerate(cases.cases):
        lines += [f"def test_case_{i+1}():", f"    {case.scenario!r}", f"    pytest.skip({('Implement ' + case.id)!r})", ""]
    (folder/"test_generated.py").write_text("\n".join(lines), encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("requirement", nargs="?", default="A product quantity must be between 0 and 100.")
    args = parser.parse_args()
    cases, mode = generate(args.requirement)
    export(cases, Path("reports"))
    print(f"Generated {len(cases.cases)} cases using {mode}. See reports/.")

