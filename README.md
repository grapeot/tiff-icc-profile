# TIFF ICC Profile Tool

Some TIFF images are exported without an embedded ICC profile even though their pixel values already assume a specific color space and transfer function. Cinema-camera still workflows are a common case: a RED V-RAPTOR X frame grabbed through DaVinci Resolve may be rendered as Display P3-D65 with ST 2084/PQ transfer, but the exported TIFF can still be untagged. Generic photo tools then open the file as an unprofiled image, which makes it look flat or gray.

This project provides a small CLI that copies a TIFF and embeds a supplied ICC profile. It ships with a bundled `Display-P3-D65-PQ-Display-Full.icc` profile for the cinema still workflow described above, while keeping the tool general enough for any TIFF that needs an explicit ICC tag.

Use this tool whenever you have a TIFF and want to apply an ICC profile to it. By default, the CLI embeds the bundled Display P3-D65 PQ profile. Use `--profile` only when you want to override that default with another ICC file.

## Install

Create and activate a local virtual environment, then install the package and test dependencies:

```bash
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
uv pip install -e .
```

Run the test suite:

```bash
python -m pytest -v
```

## Usage

Embed the bundled profile into a TIFF:

```bash
tiff-icc input.tiff output.tiff
```

Override the default profile when needed:

```bash
tiff-icc input.tiff output.tiff --profile /path/to/profile.icc
```

Inspect a file without changing it:

```bash
tiff-icc inspect input.tiff
```

The wrapper script also works before editable installation:

```bash
scripts/tiff-icc input.tiff output.tiff
```

## Agent Skill Installation

Ask a coding agent to install the root skill from `skills/tiff_icc_profile.md` into the target workspace's skill discovery chain.

The installer should start from the target workspace's `AGENTS.md` or `CLAUDE.md`, follow any routing file such as `WORKSPACE.md`, and update `rules/skills/INDEX.md` or `skills/INDEX.md` if one exists. If no index exists, add a short pointer in the workspace agent instructions.

## Privacy

The bundled ICC file is a generic workflow asset, and tests generate temporary TIFF fixtures locally. Do not add private sample media or machine-specific paths to examples.

## Limitations

The CLI is intentionally narrow: it embeds ICC profile bytes into TIFF files. It does not convert color spaces, change pixel values, infer DaVinci project settings, or parse `.drx` sidecar files.
