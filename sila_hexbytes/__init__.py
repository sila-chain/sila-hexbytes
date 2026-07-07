from importlib.metadata import (
    version as __version,
)

from .main import (
    SilaHexBytes,
)

__all__ = ["SilaHexBytes"]

__version__ = __version("sila_hexbytes")
