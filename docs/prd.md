# PRD: TIFF ICC Profile Tool

## Problem

Some TIFF images are exported without an embedded ICC profile even though their pixels already target a specific color space and transfer function. DaVinci Resolve **Gallery → Grab Still** exports are the main trigger: 8-bit TIFF, often untagged, while pixels match the project Output Color Space (e.g. P3-D65 ST.2084).

Wrong ICC tags are equally harmful: embedding Rec.2020 BT.2100 PQ on a P3-D65 export causes visible color casts (red skin tones).

## Requirements

- Provide a CLI that embeds a supplied ICC profile into a TIFF file.
- Bundle **both** P3-D65 PQ and BT.2100 PQ ICC profiles with a clear mapping to Resolve Output Color Space.
- `inspect` must report bit depth and ICC description so agents can distinguish Deliver (16-bit, tagged) from Grab Still (8-bit, untagged).
- Skill documentation must recommend **Deliver → TIFF 16-bit** as the primary export path.
- Keep the operation explicit: input TIFF, output TIFF, profile path or alias.

## Non-Goals

- No color transform or tone mapping.
- No `.drx` parsing.
- No DaVinci Resolve automation.
- No RAW decoding or camera vendor profile inference.

## Success Criteria

Running `tiff-icc input.tiff output.tiff` produces a TIFF with ICC profile bytes embedded. `python -m pytest -v` passes on a clean local environment.
