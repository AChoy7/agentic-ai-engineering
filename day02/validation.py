from pydantic import BaseModel
from typing import Literal
import json


class BugReport(BaseModel):
    title: str
    priority: Literal["low", "medium", "high"]
    team: str
    estimated_hours: int


bug = BugReport(
    title="Password reset failure",
    priority="high",
    team="backend",
    estimated_hours=3
)

print(bug)
print(bug.priority)
print(bug.model_dump())
print(bug.model_dump_json(indent=2))

print(json.dumps(
    BugReport.model_json_schema(),
    indent=2
))