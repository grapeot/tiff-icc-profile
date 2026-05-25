# Working Notes

## Changelog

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
