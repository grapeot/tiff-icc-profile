# RFC: TIFF ICC Embedding CLI

## Design

The package exposes one core operation: read profile bytes from disk, open a TIFF with Pillow, and save a new TIFF with `icc_profile=profile_bytes`. The CLI wraps that operation with predictable paths and overwrite protection.

## CLI Contract

```bash
tiff-icc input.tiff output.tiff [--profile p3-pq|bt2100-pq|/path/to/profile.icc] [--overwrite]
tiff-icc inspect input.tiff
```

Bundled profiles:

- `p3-pq` → `assets/profiles/Display-P3-D65-PQ-Display-Full.icc` (P3-D65 ST.2084)
- `bt2100-pq` → `assets/profiles/BT2100-PQ-Display-Full.icc` (Rec.2020 / BT.2100 PQ)

CLI default remains `bt2100-pq` for backward compatibility. Agents must read Resolve Output Color Space and pick the alias explicitly; see `skills/tiff_icc_profile.md`.

## Boundary

The tool tags image data. It assumes the TIFF pixels are already encoded for the target profile. Resolve **Deliver** exports usually already include ICC — inspect first and skip embedding when tagged correctly.
