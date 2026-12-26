"""Texts that show every part of the font."""

ALPHABET = """ABCDEFGHIJKLMNOPQRSTUVWXYZ
abcdefghijklmnopqrstuvwxyz
0123456789 {}[]()<>@#$%&*
+-=/\\|!?^~_'"`.,:; il1I0O"""

LATIN = """ÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØŒÙÚÛÜÝÞŠŽŁ
àáâãäåæçèéêëìíîïðñòóôõöøœùúûüýþßšžł
ăąćčęěğıłńňőřśşůűźż ŞĞİŐŰ
“double” ‘single’ „low‚ «guillemets» ‹one› – — … • ·
±×÷≠≤≥≈−¬∞ ¢£¥€ §©°µ ¡¿ ←↑→↓↔⇒⇐ ✓✗"""

CODE = """fn main() -> Result<(), Error> {
    let xs = vec![0, 1, 2, 3];
    if a != b && c >= 10 || d <= 4 { return; }
    let sum = |x| x === 1 ? a :: b : c;
    const url = `https://${host}/api`; // hello @user #42
}"""

VARIANTS = "01346790 a á g i l r y J M Q & @ $ * # | {}()"

SYMBOLS = """¤₿₹₽₺₩₦₱₫₪₴ƒ ≡≢≅∈∉⊂⊃⊆⊇∪∩∧∨∀∃∅⊕⊗⊢⊥∴√∫∑∏πΔΩλ∂⌈⌉⌊⌋⟨⟩
↕↖↗↘↙⇑⇓↦⇥⇤↵↩↪↻↺⇄ ■□▪▫▲△▼▽▶▷◆◇●○◉★☆❯❮➜ ⌘⌥⌃⇧⇪⌫⌦⏎⎋␣
⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱ ₀₁₂₃₄₅₆₇₈₉ ¼½¾⅓⅔⅛⅜⅝⅞ ªº™®© 12:30 1920x1080 X-API-KEY"""

BOXES = """┌──┬──┐ ╔══╦══╗ ╭──╮ ┏━━┳━━┓ ╒══╤══╕ ╓──╥──╖
│  │  │ ║  ║  ║ │  │ ┃  ┃  ┃ │  │  │ ║  ║  ║
├──┼──┤ ╠══╬══╣ │  │ ┣━━╋━━┫ ╞══╪══╡ ╟──╫──╢
└──┴──┘ ╚══╩══╝ ╰──╯ ┗━━┻━━┛ ╘══╧══╛ ╙──╨──╜
▁▂▃▄▅▆▇█ ░▒▓ ▏▎▍▌▋▊▉ ▖▗▘▙▚▛▜▝▞▟ ┄┅┆┇ ╱╲╳ \ue0b0\ue0b1 \ue0b3\ue0b2"""

LOCATIONS = {
    "default": "normal",
    "wght 200": '"wght" 200',
    "wght 800": '"wght" 800',
    "SQAR 100": '"SQAR" 100',
    "ROND 100": '"ROND" 100',
    "ROND 100, wght 800": '"ROND" 100, "wght" 800',
    "slnt -10": '"slnt" -10',
}
"""Title -> location on the axes, as CSS writes it."""
