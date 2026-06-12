# Working Notes

## Changelog

### 2026-06-12

- Documented DaVinci **Deliver vs Gallery Grab Still** behavior: Deliver exports 16-bit TIFF with embedded ICC; Grab Still exports 8-bit TIFF that often needs manual ICC tagging.
- Added bundled `Display-P3-D65-PQ-Display-Full.icc` for P3-D65 ST.2084 Resolve output (common Insta360 / wide-gamut HDR still workflow).
- Rewrote `skills/tiff_icc_profile.md` as a pitfall guide: inspect bit depth first, prefer Deliver, only embed ICC on legacy 8-bit exports.
- Extended `tiff-icc inspect` with `bits_per_sample`, `file_size_bytes`, and `icc_profile_description`.
- Added profile CLI aliases: `p3-pq`, `p3d65-pq`, `bt2100-pq`.
- Clarified profile map: BT.2100 (Rec.2020) vs P3-D65 PQ — wrong match causes red skin tones.

### 2026-06-08

- Replaced the previous Display P3-D65 PQ bundled profile with the verified `BT2100-PQ-Display-Full.icc` profile because the earlier profile caused a slight color shift in the RED / DaVinci HDR TIFF workflow.
- Updated the default profile path and documentation to describe the bundled profile as BT.2100 PQ.
- Validation passed: `python -m pytest -v` passed with 5 tests, and the bundled profile is 7280 bytes.

### 2026-05-24

- Created the scaffold for the TIFF ICC profile CLI.
- Added bundled Display P3-D65 PQ ICC profile asset.
- Added Python package, wrapper script, README, PRD, RFC, test plan, and skill documentation.

## Lessons Learned

- The tool should embed a profile only; color conversion would change the user's DaVinci output intent.
- **Output Color Space determines the ICC profile**, not camera brand. P3-D65 ST.2084 exports need P3 PQ, not BT.2100 Rec.2020.
- Deliver is the correct master export path; this repo exists mainly for Grab Still / untagged TIFF pitfall recovery.
- Keep real camera still samples out of the project unless they are explicitly sanitized fixtures.
