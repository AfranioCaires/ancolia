"""Which brand an icon of Nerd Fonts shows, by the name Simple Icons gives it."""

from collections.abc import Iterator

_BRAND_SETS = {"custom", "dev", "linux", "seti"}
_MIXED_SETS = {"fa", "md"}
"""Sets that mix brands and ordinary icons."""

_COMMON_WORDS = {
    "asterisk",
    "bat",
    "billboard",
    "blender",
    "bluetooth",
    "box",
    "circle",
    "comma",
    "contactlesspayment",
    "delta",
    "dolphin",
    "drone",
    "eraser",
    "flask",
    "flower",
    "ghost",
    "glide",
    "greenhouse",
    "handshake",
    "lighthouse",
    "mailbox",
    "matrix",
    "meteor",
    "midi",
    "mix",
    "nfc",
    "note",
    "nuke",
    "origin",
    "passport",
    "pi",
    "plane",
    "pretzel",
    "radar",
    "ring",
    "rocket",
    "rss",
    "satellite",
    "seat",
    "signal",
    "snowflake",
    "solid",
    "spotlight",
    "square",
    "suno",
    "svg",
    "tablecheck",
    "target",
    "thumbtack",
    "valve",
    "webrtc",
    "xml",
}
"""Names that are objects in the mixed sets: `fa-blender` is a kitchen blender."""

_NAMESAKES = {"dev-nano", "linux-crystal", "seti-shell", "seti-xml"}
"""Icons named like some other brand: `seti-shell` is a terminal, not the oil company."""

_ALIASES = {
    "alpine": "alpinelinux",
    "alpinejs": "alpinedotjs",
    "artix": "artixlinux",
    "backbonejs": "backbonedotjs",
    "bash": "gnubash",
    "cassandra": "apachecassandra",
    "cpp": "cplusplus",
    "css3": "css",
    "css3full": "css",
    "d3js": "d3",
    "discordjs": "discorddotjs",
    "emacs": "gnuemacs",
    "ember": "emberdotjs",
    "endeavour": "endeavouros",
    "githubbadge": "github",
    "githubfull": "github",
    "go2": "go",
    "godot": "godotengine",
    "hadoop": "apachehadoop",
    "html": "html5",
    "intellij": "intellijidea",
    "jaegertracing": "jaeger",
    "javascriptalt": "javascript",
    "javascriptbadge": "javascript",
    "jekyllsmall": "jekyll",
    "materialui": "mui",
    "maven": "apachemaven",
    "nextjs": "nextdotjs",
    "nodejs": "nodedotjs",
    "nodejssmall": "nodedotjs",
    "nuxtjs": "nuxt",
    "phoenix": "phoenixframework",
    "rails": "rubyonrails",
    "rollup": "rollupdotjs",
    "snappy": "snapcraft",
    "socketio": "socketdotio",
    "sublime": "sublimetext",
    "threejs": "threedotjs",
    "tomcat": "apachetomcat",
    "vitejs": "vite",
    "void": "voidlinux",
    "vue": "vuedotjs",
    "vuejs": "vuedotjs",
    "wasm": "webassembly",
    "xorg": "xdotorg",
}
"""Name in Nerd Fonts -> name in Simple Icons."""


def possible_brands(icon: str) -> Iterator[str]:
    """Names the brand of an icon such as `dev-docker` may have; none if it is not a brand."""
    family, _, name = icon.partition("-")
    slug = name.removeprefix("language_").replace("_", "")
    if not _is_brand(icon, family, slug):
        return
    yield slug
    if slug in _ALIASES:
        yield _ALIASES[slug]


def _is_brand(icon: str, family: str, slug: str) -> bool:
    if icon in _NAMESAKES:
        return False
    if family in _MIXED_SETS:
        return slug not in _COMMON_WORDS
    return family in _BRAND_SETS
