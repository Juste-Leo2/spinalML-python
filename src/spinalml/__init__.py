"""Lightweight Python runtime for SpinalML FPGA accelerators."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("spinalml")
except PackageNotFoundError:
    __version__ = "0.1.4a1"

__all__ = ["__version__"]
