"""Tools for embedding ICC profiles into TIFF images."""

from .core import DEFAULT_PROFILE_PATH, embed_icc_profile, inspect_tiff

__all__ = ["DEFAULT_PROFILE_PATH", "embed_icc_profile", "inspect_tiff"]
