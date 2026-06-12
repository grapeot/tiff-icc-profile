from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import cast

from .core import DEFAULT_PROFILE_PATH, DavinciIccError, embed_icc_profile, inspect_tiff, resolve_profile_path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tiff-icc",
        description="Embed an ICC profile into a TIFF image.",
    )
    _ = parser.add_argument("input", type=Path, help="Input TIFF file.")
    _ = parser.add_argument("output", type=Path, help="Output TIFF file.")
    _ = parser.add_argument(
        "--profile",
        default=str(DEFAULT_PROFILE_PATH),
        help=(
            "ICC profile path or alias (p3-pq, bt2100-pq). "
            f"Default: {DEFAULT_PROFILE_PATH}"
        ),
    )
    _ = parser.add_argument("--overwrite", action="store_true", help="Replace the output file if it already exists.")
    return parser


def build_inspect_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tiff-icc inspect",
        description="Inspect TIFF ICC profile metadata.",
    )
    _ = parser.add_argument("input", type=Path, help="TIFF file to inspect.")
    return parser


def _print_inspection(inspection: object) -> None:
    from .core import TiffInspection

    assert isinstance(inspection, TiffInspection)
    print(f"path={inspection.path}")
    print(f"format={inspection.format}")
    print(f"mode={inspection.mode}")
    print(f"size={inspection.size[0]}x{inspection.size[1]}")
    print(f"bits_per_sample={inspection.bits_per_sample or 'unknown'}")
    print(f"file_size_bytes={inspection.file_size_bytes}")
    print(f"has_icc_profile={str(inspection.has_icc_profile).lower()}")
    print(f"icc_profile_bytes={inspection.icc_profile_bytes}")
    if inspection.icc_profile_description:
        print(f"icc_profile_description={inspection.icc_profile_description}")


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)

    if argv[:1] == ["inspect"]:
        args = build_inspect_parser().parse_args(argv[1:])
        input_path = cast(Path, args.input)
        try:
            _print_inspection(inspect_tiff(input_path))
            return 0
        except DavinciIccError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2

    parser = build_parser()
    args = parser.parse_args(argv)
    input_path = cast(Path, args.input)
    output_path = cast(Path, args.output)
    profile_arg = cast(str, args.profile)
    overwrite = cast(bool, args.overwrite)

    try:
        profile_path = resolve_profile_path(profile_arg)
        written = embed_icc_profile(input_path, output_path, profile_path, overwrite=overwrite)
        print(f"wrote={written}")
        print(f"profile={profile_path}")
        return 0
    except DavinciIccError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
