"""niche: niche profiles and the use cases that turn data into a scene (SAD section 4): one object, comparison, map journey, archive photo and timeline."""
from .contracts.image_source import ImageSource
from .contracts.presentation import BookletBuilder, EpisodeLearningLoader, HtmlRenderer, PdfBookletWriter, PresentationBuilder
from .contracts.use_case import UseCase
from .impl.booklet_builder import Amn15BookletBuilder
from .impl.episode_learning_loader import JsonEpisodeLearningLoader
from .impl.presentation_builder import Amn15PresentationBuilder
from .impl.single_object_use_case import SingleObjectUseCase
from .impl.situations import ArchivePhotoUseCase, ComparisonUseCase, MapJourneyUseCase, TimelineUseCase
from .models.requests import ArchivePhotoRequest, ComparisonRequest, MapJourneyRequest, NicheProfile, SingleObjectRequest, TimelineRequest

__all__ = [
    "Amn15BookletBuilder",
    "Amn15PresentationBuilder",
    "ArchivePhotoRequest",
    "ArchivePhotoUseCase",
    "BookletBuilder",
    "ComparisonRequest",
    "ComparisonUseCase",
    "EpisodeLearningLoader",
    "HtmlRenderer",
    "ImageSource",
    "JsonEpisodeLearningLoader",
    "MapJourneyRequest",
    "MapJourneyUseCase",
    "NicheProfile",
    "PdfBookletWriter",
    "PresentationBuilder",
    "SingleObjectRequest",
    "SingleObjectUseCase",
    "TimelineRequest",
    "TimelineUseCase",
    "UseCase",
]
