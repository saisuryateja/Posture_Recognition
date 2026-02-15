import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

@dataclass
class PostureConfigParams:
    shoulder_deviation_threshold: float
    horizontal_angle: float
    head_ratio_threshold: float

class ConfigLoader:
    _instance = None
    _config: PostureConfigParams = None

    #cls is used instead of self as this config is common for all the entire application
    @classmethod
    def load(cls, path: str = None):
        if path is None:
            # Resolve path relative to this file (params.py)
            base_dir = Path(__file__).resolve().parent
            path = base_dir / "posture_config.xml"
        
        try:
            tree = ET.parse(path)
            root = tree.getroot()
            
            cls._config = PostureConfigParams(
                shoulder_deviation_threshold=float(root.find("Shoulders/DeviationThreshold").text),
                horizontal_angle=float(root.find("Shoulders/HorizontalAngle").text),
                head_ratio_threshold=float(root.find("Head/RatioThreshold").text)
            )
            return cls._config
    
        except Exception as e:
            print(f"Error loading config: {e}. Using defaults.")
            return PostureConfigParams(5.0, 180.0, 0.02)

    @classmethod
    def get(cls):
        if cls._config is None:
            return cls.load()
        return cls._config
