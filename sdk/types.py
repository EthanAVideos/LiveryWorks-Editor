"""
Type definitions and data classes for the SDK
"""

from dataclasses import dataclass
from typing import Optional, List, Tuple

@dataclass
class ModelInfo:
    """Information about a loaded model"""
    path: str
    vertices: int
    faces: int
    uv_count: int
    scale: float
    texture_path: Optional[str]
    size: Tuple[float, float, float]

@dataclass
class LogoInfo:
    """Information about a logo"""
    path: str
    position: Tuple[float, float, float]
    width: float
    height: float
    rotation: float
    uv_position: Tuple[float, float]

@dataclass
class AddonMetadata:
    """Metadata for an addon"""
    name: str
    version: str
    author: str
    description: str
    file: str
    enabled: bool = True
