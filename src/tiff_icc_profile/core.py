from __future__ import annotations

import struct
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, UnidentifiedImageError

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PROFILE_PATH = PROJECT_ROOT / "assets" / "profiles" / "BT2100-PQ-Display-Full.icc"
P3D65_PQ_PROFILE_PATH = PROJECT_ROOT / "assets" / "profiles" / "Display-P3-D65-PQ-Display-Full.icc"

PROFILE_ALIASES: dict[str, Path] = {
    "bt2100-pq": DEFAULT_PROFILE_PATH,
    "p3-pq": P3D65_PQ_PROFILE_PATH,
    "p3d65-pq": P3D65_PQ_PROFILE_PATH,
}


@dataclass(frozen=True)
class TiffInspection:
    path: Path
    format: str | None
    mode: str
    size: tuple[int, int]
    bits_per_sample: str | None
    file_size_bytes: int
    has_icc_profile: bool
    icc_profile_bytes: int
    icc_profile_description: str | None


class DavinciIccError(RuntimeError):
    """Raised when a TIFF ICC correction operation cannot be completed."""


def resolve_profile_path(profile: Path | str) -> Path:
    key = str(profile).strip().lower()
    if key in PROFILE_ALIASES:
        return PROFILE_ALIASES[key]

    path = Path(profile).expanduser().resolve()
    if not path.exists():
        raise DavinciIccError(f"ICC profile does not exist: {path}")
    return path


def _format_bits_per_sample(raw: object) -> str | None:
    if raw is None:
        return None
    if isinstance(raw, int):
        return str(raw)
    if isinstance(raw, tuple):
        return " ".join(str(value) for value in raw)
    return str(raw)


def _icc_profile_description(profile_bytes: bytes) -> str | None:
    if len(profile_bytes) < 128:
        return None

    tag_count = struct.unpack_from(">I", profile_bytes, 128)[0]
    for index in range(tag_count):
        offset = 132 + index * 12
        if offset + 12 > len(profile_bytes):
            break
        signature, _offset, size = struct.unpack_from(">4sII", profile_bytes, offset)
        if signature != b"desc":
            continue
        data_offset = struct.unpack_from(">I", profile_bytes, _offset + 8)[0]
        if data_offset + 12 > len(profile_bytes):
            return None
        text_offset = data_offset + 12
        if text_offset + 4 > len(profile_bytes):
            return None
        text_length = struct.unpack_from(">I", profile_bytes, text_offset)[0]
        text_start = text_offset + 4
        text_end = min(text_start + text_length, len(profile_bytes))
        raw = profile_bytes[text_start:text_end]
        for encoding in ("utf-16-be", "utf-8", "latin-1"):
            try:
                return raw.decode(encoding).strip("\x00")
            except UnicodeDecodeError:
                continue
    return None


def embed_icc_profile(input_path: Path, output_path: Path, profile_path: Path = DEFAULT_PROFILE_PATH, *, overwrite: bool = False) -> Path:
    input_path = input_path.expanduser().resolve()
    output_path = output_path.expanduser().resolve()
    profile_path = resolve_profile_path(profile_path)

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
            icc_bytes = icc_profile if isinstance(icc_profile, bytes) else b""
            return TiffInspection(
                path=path,
                format=image.format,
                mode=image.mode,
                size=image.size,
                bits_per_sample=_format_bits_per_sample(image.tag_v2.get(258) if hasattr(image, "tag_v2") else None),
                file_size_bytes=path.stat().st_size,
                has_icc_profile=bool(icc_bytes),
                icc_profile_bytes=len(icc_bytes),
                icc_profile_description=_icc_profile_description(icc_bytes) if icc_bytes else None,
            )
    except UnidentifiedImageError as exc:
        raise DavinciIccError(f"File is not a readable image: {path}") from exc
