"""Command-line interface for the documentary factory starter."""
from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
import yaml

ROOT = Path(__file__).resolve().parents[2]

def load_settings() -> dict:
    settings_path = ROOT / "config" / "settings.yaml"
    with settings_path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}

def create_plan(topic: str, minutes: int) -> Path:
    if not topic.strip():
        raise ValueError("Topic cannot be empty.")
    if minutes < 1 or minutes > 240:
        raise ValueError("Duration must be between 1 and 240 minutes.")
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    safe_topic = "-".join(topic.lower().split())[:48].strip("-") or "documentary"
    project_dir = ROOT / "output" / f"{stamp}-{safe_topic}"
    project_dir.mkdir(parents=True, exist_ok=False)
    brief = (
        f"# Documentary brief: {topic}\n\n"
        f"- Target duration: {minutes} minutes\n"
        "- Audience: define before scripting\n"
        "- Central question: write one compelling question\n"
        "- Thesis: summarize the evidence-based answer\n"
        "- Tone: cinematic, clear, and evidence-led\n\n"
        "## Research requirements\n\n"
        "- Gather primary sources where possible.\n"
        "- Record source title, publisher, date, URL, and relevant passage.\n"
        "- Separate confirmed facts, disputed claims, and speculation.\n"
        "- Verify names, dates, numbers, and quotations.\n"
    )
    checklist = (
        "# Production checklist\n\n"
        "- [ ] Define audience and central question\n"
        "- [ ] Collect and verify sources\n"
        "- [ ] Build chapter outline\n"
        "- [ ] Draft narration and fact-check notes\n"
        "- [ ] Review script for accuracy and pacing\n"
        "- [ ] Create storyboard and asset list\n"
        "- [ ] Confirm usage rights for all media\n"
        "- [ ] Generate and review narration\n"
        "- [ ] Assemble edit and captions\n"
        "- [ ] Render and quality-check final video\n"
    )
    (project_dir / "brief.md").write_text(brief, encoding="utf-8")
    (project_dir / "production_checklist.md").write_text(checklist, encoding="utf-8")
    return project_dir

def main() -> None:
    load_dotenv(ROOT / ".env")
    parser = argparse.ArgumentParser(prog="documentary-factory")
    subparsers = parser.add_subparsers(dest="command", required=True)
    plan_parser = subparsers.add_parser("plan", help="Create a documentary project brief")
    plan_parser.add_argument("--topic", required=True, help="Documentary topic")
    plan_parser.add_argument("--minutes", type=int, default=30, help="Target duration")
    args = parser.parse_args()
    if args.command == "plan":
        try:
            settings = load_settings()
            project_dir = create_plan(args.topic, args.minutes)
            print(f"Created project: {project_dir.relative_to(ROOT)}")
            print(f"Configured default resolution: {settings.get("project", {}).get("resolution", "not set")}")
        except (OSError, ValueError, yaml.YAMLError) as exc:
            parser.error(str(exc))

if __name__ == "__main__":
    main()