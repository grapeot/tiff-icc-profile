from pathlib import Path

from PIL import Image
from pytest import CaptureFixture

from tiff_icc_profile.cli import main


def create_tiff(path: Path) -> None:
    image = Image.new("RGB", (2, 2), color=(12, 34, 56))
    image.save(path, format="TIFF")


def test_cli_writes_output_with_default_profile(tmp_path: Path, capsys: CaptureFixture[str]) -> None:
    input_path = tmp_path / "input.tiff"
    output_path = tmp_path / "output.tiff"
    create_tiff(input_path)

    exit_code = main([str(input_path), str(output_path)])

    assert exit_code == 0
    assert output_path.exists()
    assert "wrote=" in capsys.readouterr().out


def test_cli_inspects_tiff(tmp_path: Path, capsys: CaptureFixture[str]) -> None:
    input_path = tmp_path / "input.tiff"
    create_tiff(input_path)

    exit_code = main(["inspect", str(input_path)])

    output = capsys.readouterr().out

    assert exit_code == 0
    assert "format=TIFF" in output
    assert "has_icc_profile=false" in output
    assert "bits_per_sample=" in output
    assert "file_size_bytes=" in output
