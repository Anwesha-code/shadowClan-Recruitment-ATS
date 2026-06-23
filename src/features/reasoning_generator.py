from __future__ import annotations
from typing import Dict, Any


def generate_reasoning(candidate: Dict[str, Any], rank: int, final_score: float) -> str:
    title = candidate.get("profile_title") or "Unknown"
    years = candidate.get("years_of_experience", 0.0) or 0.0
    skills_count = candidate.get("retrieval_specialist_signal_count", 0) or 0

    rate = candidate.get("recruiter_response_rate", 0.0) or 0.0
    return f"{title} with {years} yrs; {skills_count} AI core skills; response rate {rate:.2f}."
