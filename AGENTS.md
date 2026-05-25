# AGENTS.md

This project is a Python CLI for embedding ICC profiles into TIFF images.

## Project Structure

- `src/tiff_icc_profile/` contains the importable Python package.
- `scripts/tiff-icc` is the stable human/agent CLI entrypoint.
- `assets/profiles/` stores bundled ICC profiles.
- `tests/` contains offline pytest coverage with generated fixtures.
- `docs/` contains product, architecture, working, and test notes.
- `skills/` contains the skill workflow documentation.

## Working Rules

- Keep examples generic. Do not add private paths, real credentials, private hosts, or personal data.
- Update `docs/working.md` after meaningful changes and record validation results.
- Use a local `.venv` created with `uv venv` when running Python commands in this workspace.
- Install dependencies with `uv pip install -r requirements.txt` and `uv pip install -e .`.
- Preserve `scripts/tiff-icc` as the stable CLI wrapper.
- The bundled ICC profile is the default. Treat alternate profiles as explicit CLI overrides through `--profile`.
- Do not commit without an explicit user request.
