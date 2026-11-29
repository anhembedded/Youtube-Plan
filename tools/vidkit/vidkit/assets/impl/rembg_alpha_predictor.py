"""The mask model through `rembg` (BiRefNet by default, D-174), loaded only when a cut-out is asked for."""
from __future__ import annotations

from PIL import Image

from vidkit.core import Reporter

from ..contracts.matting import AlphaPredictor
from ..models.errors import AssetError, MattingUnavailable

__all__ = ["RembgAlphaPredictor"]

INSTALL = 'install the optional packages: python -m pip install "rembg[cpu]" pymatting numpy'


class RembgAlphaPredictor(AlphaPredictor):
    """One `rembg` session per instance. `rembg` keeps model files in the user's cache outside the repository and downloads a missing one (about 1 GB for
    `birefnet-general`, D-028: never committed).

    >>> RembgAlphaPredictor("birefnet-general", None).model
    'birefnet-general'
    """

    def __init__(self, model: str, reporter: Reporter | None) -> None:
        self.model, self._reporter, self._session = model, reporter, None

    def _open(self):
        try:
            from rembg import new_session, remove
        except (ImportError, SystemExit) as e:        # rembg calls sys.exit when no onnxruntime backend is installed
            raise MattingUnavailable(f"cutting out needs rembg, which cannot be imported: {e}", fix=INSTALL) from e
        if self._session is None:
            if self._reporter is not None:
                self._reporter.info(f"loading the matting model {self.model} (a missing model is downloaded to the rembg cache first)")
            try:
                self._session = new_session(self.model)
            except Exception as e:
                raise MattingUnavailable(f"the matting model {self.model!r} cannot start: {type(e).__name__}: {e}", fix="check the model name and, for a first run, the network") from e
        return remove

    def alpha(self, image: Image.Image) -> Image.Image:
        remove = self._open()
        try:
            return remove(image, session=self._session, only_mask=True)
        except Exception as e:          # the model runtime raises its own types; one photograph's failure must not look like a crash of the tool
            raise AssetError(f"the matting model failed: {type(e).__name__}: {e}", fix="check free memory, or try a smaller picture or another --model") from e
