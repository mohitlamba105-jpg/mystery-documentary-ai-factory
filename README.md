# Mystery Documentary AI Factory

An extensible Python starter project for planning and producing long-form documentary videos. It is designed for a MacBook Air or other local machine and keeps provider integrations modular.

## Current status

- Project structure and command-line starter are included.
- Configuration is loaded from YAML.
- The `plan` command creates a project brief and production checklist.
- Claude, Gemini, ElevenLabs, and FFmpeg are integration points to implement and configure. No API calls are made by default.
- Never commit real API keys, credentials, private source material, or copyrighted media.

## Requirements

- Python 3.10 or newer
- FFmpeg installed and available on PATH for later rendering workflows

## Setup (macOS)

```bash
git clone https://github.com/mohitlamba105-jpg/mystery-documentary-ai-factory.git
cd mystery-documentary-ai-factory
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

Edit config/settings.yaml to set your defaults. Add credentials only to your local .env file. The .env file is ignored by Git.

## Create a documentary project

```bash
python -m documentary_factory plan --topic "The Darkest Secrets of the CIA" --minutes 30
```

The command creates a timestamped folder under output/ containing brief.md and production_checklist.md.

## Project layout

```text
config/                  YAML settings
docs/                    Workflow and safety notes
src/documentary_factory/ Python package and CLI
templates/               Reusable documentary brief
output/                  Generated local projects (git-ignored)
.env.example             Names of supported environment variables
```

## Planned workflow

1. Research: collect verifiable sources and record citations.
2. Script: create an outline, narration, and fact-check notes.
3. Storyboard: map narration sections to visual ideas and licensed assets.
4. Voice: generate narration through a configured text-to-speech provider.
5. Edit: assemble media and audio with FFmpeg.
6. Review: check factual accuracy, rights, audio levels, captions, and final export.

## Safety and quality

- Treat generated research as unverified until checked against reliable sources.
- Keep source URLs and publication details with every factual claim.
- Use only media you own, have licensed, or are permitted to use.
- Respect platform rules, privacy, and applicable law.
- Keep secrets in .env or a secret manager; never paste them into source files.

## License

MIT. See LICENSE.