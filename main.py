"""
main.py
=======
CLI entry point. Wires up default InterviewParameters and starts the
VoiceInterviewEngine loop.

Run from the project's parent directory with:
    python -m voice_interview_engine.main
"""

from .config import InterviewParameters
from .engine import VoiceInterviewEngine


def main() -> None:
    params = InterviewParameters(
        phone_number="+10000000000",
        job_role="Backend Software Engineer",
        technical_topics=[
            "distributed systems",
            "database indexing",
            "API design",
            "concurrency",
        ],
    )

    engine = VoiceInterviewEngine(params)
    engine.run()


if __name__ == "__main__":
    main()
