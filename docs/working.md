# Working Notes

## Changelog

### 2026-06-08

- Replaced the previous Display P3-D65 PQ bundled profile with the verified `BT2100-PQ-Display-Full.icc` profile because the earlier profile caused a slight color shift in the RED / DaVinci HDR TIFF workflow.
- Updated the default profile path and documentation to describe the bundled profile as BT.2100 PQ.
- Validation passed: `python -m pytest -v` passed with 5 tests, and the bundled profile is 7280 bytes.

### 2026-05-24

- Created the scaffold for the TIFF ICC profile CLI.
- Added bundled Display P3-D65 PQ ICC profile asset.
- Added Python package, wrapper script, README, PRD, RFC, test plan, and skill documentation.
- Renamed the project from a DaVinci-specific framing to a general TIFF ICC profile tool while keeping cinema-camera stills as the motivating scenario.
- Fixed the wrapper script to use the project `.venv` Python first and fall back to `python3`.
- Validation passed: source LSP diagnostics clean, `python -m pytest -v` passed with 5 tests, wrapper smoke test embedded a 7240-byte ICC profile, and the public privacy scan returned no matches.
- Clarified the skill trigger: use this tool whenever the user has a TIFF and wants to apply an ICC profile; the bundled profile is the default unless `--profile` is provided.
- Removed environment configuration from the scaffold because profile selection is handled by the CLI switch.

## Lessons Learned

- The tool should embed a profile only; color conversion would change the user's DaVinci output intent.
- Keep real camera still samples out of the project unless they are explicitly sanitized fixtures.
