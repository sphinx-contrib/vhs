import pytest
import sphinx.errors
import vhs
from sphinx.testing import util


@pytest.fixture
def resolve_kwargs(monkeypatch: pytest.MonkeyPatch) -> dict[str, object]:
    kwargs: dict[str, object] = {}

    def resolve(**kw: object):
        kwargs.update(kw)
        raise vhs.VhsError("stop before rendering")

    monkeypatch.setattr(vhs, "resolve", resolve)
    return kwargs


def _build(app: util.SphinxTestApp):
    with pytest.raises(sphinx.errors.ExtensionError, match="stop before rendering"):
        app.build()


@pytest.mark.sphinx("html", testroot="basics")
def test_defaults(app: util.SphinxTestApp, resolve_kwargs: dict[str, object]):
    _build(app)

    assert resolve_kwargs["version"] is None
    assert resolve_kwargs["min_version"] == "2.0.0"
    assert resolve_kwargs["max_version"] == "3.0.0"
    assert resolve_kwargs["ffmpeg_version"] is None
    assert resolve_kwargs["ffmpeg_min_version"] is None
    assert resolve_kwargs["ffmpeg_max_version"] is None


@pytest.mark.sphinx(
    "html",
    testroot="basics",
    confoverrides={"vhs_version": "2.0.1", "vhs_min_version": "2.0.0"},
)
def test_exact_version_drops_bounds(
    app: util.SphinxTestApp, resolve_kwargs: dict[str, object]
):
    _build(app)

    assert resolve_kwargs["version"] == "2.0.1"
    assert resolve_kwargs["min_version"] is None
    assert resolve_kwargs["max_version"] is None


@pytest.mark.sphinx(
    "html",
    testroot="basics",
    confoverrides={
        "vhs_ffmpeg_version": "8.0",
        "vhs_ffmpeg_min_version": "7.0",
        "vhs_ffmpeg_max_version": "9.0",
    },
)
def test_ffmpeg_settings_pass_through(
    app: util.SphinxTestApp, resolve_kwargs: dict[str, object]
):
    _build(app)

    assert resolve_kwargs["ffmpeg_version"] == "8.0"
    assert resolve_kwargs["ffmpeg_min_version"] == "7.0"
    assert resolve_kwargs["ffmpeg_max_version"] == "9.0"
