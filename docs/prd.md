# PRD: TIFF ICC Profile Tool

## Problem

Some TIFF images are exported without an embedded ICC profile even though their pixels already target a specific color space and transfer function. Cinema-camera still workflows make this visible: a RED V-RAPTOR X frame grabbed through DaVinci Resolve may be rendered for BT.2100 PQ HDR output, while the TIFF remains untagged. Generic photo processors may then render it as a flat, gray, or subtly color-shifted image.

## Users

The primary user is a photographer, video creator, or cinematographer who has a TIFF file with known image encoding but missing ICC metadata.

## Requirements

- Provide a CLI that embeds a supplied ICC profile into a TIFF file.
- Bundle a BT.2100 PQ ICC profile for the default HDR TIFF workflow.
- Keep the operation explicit: input TIFF, output TIFF, optional profile path.
- Treat the bundled profile as the default whenever the user asks to apply an ICC profile without specifying another one.
- Provide an inspect command to verify whether a TIFF has embedded ICC bytes.
- Include offline tests that generate temporary TIFF fixtures.

## Non-Goals

- No color transform or tone mapping.
- No `.drx` parsing.
- No DaVinci Resolve automation.
- No RAW decoding or camera vendor profile inference.

## Success Criteria

Running `tiff-icc input.tiff output.tiff` produces a TIFF with ICC profile bytes embedded. `python -m pytest -v` passes on a clean local environment.
