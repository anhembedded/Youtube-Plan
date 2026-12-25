"""assets: fonts, pictures and the asset register (SAD section 4)."""
from .contracts.matting import AlphaPredictor, ArtifactMatter, CutoutSheet, ForegroundEstimator
from .contracts.register import AssetRegister
from .impl.cached_natural_earth_source import CachedNaturalEarthSource
from .impl.file_character_bundle_source import FileCharacterBundleSource
from .impl.file_font_source import FileFontSource
from .impl.image_store import ImageStore
from .impl.markdown_asset_register import MarkdownAssetRegister
from .impl.pillow_cutout_sheet import PillowCutoutSheet
from .impl.aligned_cutout import aligned_cutout
from .impl.background_fill import fill_background
from .impl.depth_prep import prepare_depth_package
from .impl.pymatting_foreground import PymattingForegroundEstimator
from .impl.rembg_alpha_predictor import RembgAlphaPredictor
from .impl.standard_artifact_matter import StandardArtifactMatter
from .models.errors import AssetError, FontNotFound, ImageTooLarge, MattingUnavailable
from .models.matting import Cutout, CutoutReport, CutoutSettings
from .models.register import AssetIssue, AssetRecord

__all__ = ["AssetError", "AssetIssue", "AssetRecord", "AssetRegister", "AlphaPredictor", "ArtifactMatter", "Cutout", "CutoutReport", "CutoutSettings", "CutoutSheet", "FileCharacterBundleSource", "ForegroundEstimator", "MattingUnavailable", "PillowCutoutSheet", "PymattingForegroundEstimator", "RembgAlphaPredictor", "StandardArtifactMatter", "CachedNaturalEarthSource", "FileFontSource", "FontNotFound", "ImageStore", "ImageTooLarge", "MarkdownAssetRegister", "aligned_cutout", "fill_background", "prepare_depth_package"]
