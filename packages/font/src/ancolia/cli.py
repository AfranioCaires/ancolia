"""Command line of Ancolia Mono."""

import argparse
import sys
from collections.abc import Sequence

from ancolia.artwork import write_artwork
from ancolia.build import NERD_FONT, VARIABLE_FONT, build_custom, build_family
from ancolia.design.axes import AXES
from ancolia.paths import DIST
from ancolia.proof import write_proof


def _axis_value(text: str) -> tuple[str, float]:
    tag, _, value = text.partition("=")
    axis = next((axis for axis in AXES if axis.tag == tag), None)
    try:
        number = float(value)
    except ValueError:
        number = None
    if axis is None or number is None or not axis.minimum <= number <= axis.maximum:
        ranges = ", ".join(f"{a.tag}={a.minimum:g}..{a.maximum:g}" for a in AXES)
        raise argparse.ArgumentTypeError(f"got {text!r}; use {ranges}")
    return tag, number


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ancolia", description=__doc__)
    commands = parser.add_subparsers(required=True)

    build = commands.add_parser("build", help="write the variable and static fonts to dist/")
    build.add_argument("--nerd", action="store_true", help="also write the Nerd Font version")
    build.set_defaults(run=_build)

    custom = commands.add_parser("custom", help="write a version with your own choices")
    custom.add_argument("name", help="name of the family, such as 'My Mono'")
    custom.add_argument("--axis", action="append", default=[], type=_axis_value, metavar="TAG=N")
    custom.add_argument("--feature", action="append", default=[], metavar="cv01")
    custom.add_argument("--nerd", action="store_true", help="include the Nerd Font icons")
    custom.set_defaults(run=_custom)

    proof = commands.add_parser("proof", help="write dist/proof.html to review the drawings")
    proof.set_defaults(run=_proof)

    web = commands.add_parser("web-data", help="write what the website reads to apps/web/")
    web.set_defaults(run=_web_data)

    artwork = commands.add_parser("artwork", help="write the images of the README to assets/")
    artwork.set_defaults(run=_artwork)
    return parser


def _build(args: argparse.Namespace) -> None:
    for file in build_family(nerd=args.nerd):
        print(file)


def _custom(args: argparse.Namespace) -> None:
    for file in build_custom(args.name, dict(args.axis), args.feature, nerd=args.nerd):
        print(file)


def _proof(_: argparse.Namespace) -> None:
    if not VARIABLE_FONT.exists():
        raise ValueError("run `ancolia build` first")
    DIST.mkdir(exist_ok=True)
    print(write_proof(VARIABLE_FONT, DIST / "proof.html"))


def _web_data(_: argparse.Namespace) -> None:
    try:
        from ancolia.web_data import write_web_data
    except ImportError as error:
        raise ValueError(
            f'{error.name} is missing: install it with `uv pip install -e ".[web]"`'
        ) from error
    if not (VARIABLE_FONT.exists() and NERD_FONT.exists()):
        raise ValueError("run `ancolia build --nerd` first")
    write_web_data(VARIABLE_FONT, NERD_FONT)


def _artwork(_: argparse.Namespace) -> None:
    for file in write_artwork():
        print(file)


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        args.run(args)
    except (ValueError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0
