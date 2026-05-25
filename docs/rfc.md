# RFC: TIFF ICC Embedding CLI

## Design

The package exposes one core operation: read profile bytes from disk, open a TIFF with Pillow, and save a new TIFF with `icc_profile=profile_bytes`. The CLI wraps that operation with predictable paths and overwrite protection.

## CLI Contract

```bash
tiff-icc input.tiff output.tiff [--profile profile.icc] [--overwrite]
tiff-icc inspect input.tiff
```

The default profile is `assets/profiles/Display-P3-D65-PQ-Display-Full.icc`. The `--profile` switch is the only override mechanism; there is no environment-based profile selection.

## Error Handling

The CLI returns exit code `2` for expected user errors such as missing input, missing profile, non-TIFF input, or existing output without `--overwrite`.

## Boundary

The tool tags image data. It assumes the TIFF pixels are already encoded for the target profile. In the cinema still example, Resolve produced Display P3-D65 PQ pixels and the missing piece is the embedded profile tag.

## Future Options

- Add batch processing for a folder of stills.
- Add sidecar-preserving metadata handling if real DaVinci TIFF exports require it.
- Add named profile shortcuts, such as `--profile p3-pq`, if more Resolve output color spaces enter the workflow.
