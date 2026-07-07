"""
config.py
=========
Layer 1: Parameter & Identity Ingestion.

Holds the dynamic operational arguments for a single interview session.
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from typing import List, Optional
from pydantic import BaseModel, Field
from typing import List


@dataclass
class InterviewParameters:
    """Dynamic operational arguments for a single interview session."""

    phone_number: str
    job_role: str
    technical_topics: List[str]
    candidate_name: Optional[str] = None
    session_id: str = field(default_factory=lambda: str(uuid.uuid4()))

    def topics_as_text(self) -> str:
        return ", ".join(self.technical_topics)


class InterviewEvaluation(BaseModel):
    summary: str = Field(description="A 3-4 sentence comprehensive summary of the candidate's technical performance and communication style.")
    status: str = Field(description="Must be exactly one of these strings: 'SELECTED', 'REJECTED', or 'ROUND_2_PENDING'")
    score_out_of_100: int = Field(description="An integer technical rating based strictly on their technical depth across the targeted topics.")
    core_strengths: List[str] = Field(description="Bullet points of where the candidate excelled.")
    areas_of_improvement: List[str] = Field(description="Constructive technical gaps observed during the screening.")
