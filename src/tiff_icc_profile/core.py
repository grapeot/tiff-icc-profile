from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PIL import Image, UnidentifiedImageError

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PROFILE_PATH = PROJECT_ROOT / "assets" / "profiles" / "Display-P3-D65-PQ-Display-Full.icc"


@dataclass(frozen=True)
class TiffInspection:
    path: Path
    format: str | None
    mode: str
    size: tuple[int, int]
    has_icc_profile: bool
    icc_profile_bytes: int


class DavinciIccError(RuntimeError):
    """Raised when a TIFF ICC correction operation cannot be completed."""


def embed_icc_profile(input_path: Path, output_path: Path, profile_path: Path = DEFAULT_PROFILE_PATH, *, overwrite: bool = False) -> Path:
    input_path = input_path.expanduser().resolve()
    output_path = output_path.expanduser().resolve()
    profile_path = profile_path.expanduser().resolve()

    if not input_path.exists():
        raise DavinciIccError(f"Input TIFF does not exist: {input_path}")
    if not profile_path.exists():
        raise DavinciIccError(f"ICC profile does not exist: {profile_path}")
    if output_path.exists() and not overwrite:
        raise DavinciIccError(f"Output already exists: {output_path}. Pass --overwrite to replace it.")

    profile_bytes = profile_path.read_bytes()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        with Image.open(input_path) as image:
            if image.format != "TIFF":
                raise DavinciIccError(f"Input is {image.format or 'unknown format'}, expected TIFF: {input_path}")
            image.save(output_path, format="TIFF", icc_profile=profile_bytes)
    except UnidentifiedImageError as exc:
        raise DavinciIccError(f"Input is not a readable image: {input_path}") from exc

    return output_path


def inspect_tiff(path: Path) -> TiffInspection:
    path = path.expanduser().resolve()
    if not path.exists():
        raise DavinciIccError(f"File does not exist: {path}")

    try:
        with Image.open(path) as image:
            icc_profile = image.info.get("icc_profile")
            return TiffInspection(
                path=path,
                format=image.format,
                mode=image.mode,
                size=image.size,
                has_icc_profile=bool(icc_profile),
                icc_profile_bytes=len(icc_profile) if isinstance(icc_profile, bytes) else 0,
            )
    except UnidentifiedImageError as exc:
        raise DavinciIccError(f"File is not a readable image: {path}") from exc
