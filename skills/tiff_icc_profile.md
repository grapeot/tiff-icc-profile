# TIFF ICC Profile Skill

## Purpose

Use this skill whenever a user has a TIFF and wants to apply or embed an ICC profile. The default operation uses the bundled Display P3-D65 PQ profile. Use `--profile` only when the user explicitly provides another ICC file.

Cinema-camera stills from DaVinci Resolve are a common example, especially Display P3-D65 with ST 2084/PQ transfer.

## When To Use

- A TIFF looks gray, flat, or untagged in photo software.
- The user knows the Resolve output color space and gamma but the TIFF lacks an embedded ICC profile.
- The user says they have a TIFF and want to apply an ICC profile, attach a profile, embed a profile, or tag it with a profile.
- The task is to embed or verify an ICC profile, not to transform colors.

## Setup

From this repository root:

```bash
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
uv pip install -e .
```

If installing this skill into another workspace, add one pointer to this file in the workspace skill index. Keep any workspace-specific profile paths or local folder routes in that workspace's private rules.

## Workflow

First inspect the TIFF:

```bash
tiff-icc inspect input.tiff
```

Then embed the default bundled profile:

```bash
tiff-icc input.tiff output.tiff
```

Override the default only when the user supplies another profile:

```bash
tiff-icc input.tiff output.tiff --profile /path/to/profile.icc
```

Verify the output:

```bash
tiff-icc inspect output.tiff
```

## Constraints

- Do not perform color conversion unless the user explicitly asks for it.
- Do not overwrite the input file by default. Write a new output file or pass `--overwrite` only when the user asks.
- Do not ask for a profile path when the user accepts the default bundled ICC profile.
- Do not assume application sidecars contain the missing ICC profile.
- Do not add private sample media to the project.
