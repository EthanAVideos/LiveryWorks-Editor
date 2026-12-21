"""
LiveryWorks Editor SDK
Official development kit for creating addons
"""

from .api import LiverySDK
from .helpers import *
from .types import *

# Create singleton SDK instance that addons import
sdk = LiverySDK()

__version__ = "1.0.0"
