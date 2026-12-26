from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
CACHE = PROJECT / ".cache"
DIST = PROJECT / "dist"

REPOSITORY = PROJECT.parents[1]
ASSETS = REPOSITORY / "assets"
WEB = REPOSITORY / "apps" / "web"
WEBFONT = REPOSITORY / "packages" / "webfont"
