from pathlib import Path

import pytest
from PIL import Image

from tiff_icc_profile.core import (
    DEFAULT_PROFILE_PATH,
    P3D65_PQ_PROFILE_PATH,
    DavinciIccError,
    embed_icc_profile,
    inspect_tiff,
    resolve_profile_path,
)


def create_tiff(path: Path) -> None:
    image = Image.new("RGB", (4, 3), color=(128, 64, 32))
    image.save(path, format="TIFF")


def test_embed_icc_profile_adds_profile_bytes(tmp_path: Path) -> None:
    input_path = tmp_path / "input.tiff"
    output_path = tmp_path / "output.tiff"
    create_tiff(input_path)

    embed_icc_profile(input_path, output_path, DEFAULT_PROFILE_PATH)

    inspection = inspect_tiff(output_path)
    assert inspection.format == "TIFF"
    assert inspection.has_icc_profile is True
    assert inspection.icc_profile_bytes == DEFAULT_PROFILE_PATH.stat().st_size


def test_embed_icc_profile_refuses_to_overwrite_by_default(tmp_path: Path) -> None:
    input_path = tmp_path / "input.tiff"
    output_path = tmp_path / "output.tiff"
    create_tiff(input_path)
    create_tiff(output_path)

    with pytest.raises(DavinciIccError, match="Output already exists"):
        embed_icc_profile(input_path, output_path, DEFAULT_PROFILE_PATH)


def test_inspect_tiff_reports_missing_profile(tmp_path: Path) -> None:
    input_path = tmp_path / "input.tiff"
    create_tiff(input_path)

    inspection = inspect_tiff(input_path)
    assert inspection.has_icc_profile is False
    assert inspection.icc_profile_bytes == 0
    assert inspection.bits_per_sample is not None
    assert inspection.file_size_bytes == input_path.stat().st_size
    assert inspection.icc_profile_description is None


def test_resolve_profile_path_aliases() -> None:
    assert resolve_profile_path("p3-pq") == P3D65_PQ_PROFILE_PATH
    assert resolve_profile_path("bt2100-pq") == DEFAULT_PROFILE_PATH


def test_embed_icc_profile_with_p3_alias(tmp_path: Path) -> None:
    input_path = tmp_path / "input.tiff"
    output_path = tmp_path / "output.tiff"
    create_tiff(input_path)

    embed_icc_profile(input_path, output_path, "p3-pq")

    inspection = inspect_tiff(output_path)
    assert inspection.has_icc_profile is True
    assert inspection.icc_profile_bytes == P3D65_PQ_PROFILE_PATH.stat().st_size
    assert inspection.icc_profile_description is not None
