# DESIGN.md · Ancolia

## Product

The website of Ancolia Mono, an open variable font for code. Visitors want to know whether they like the drawing and how to get it.

Sections, in order:

1. Opening: the name and a building with its last lit window; language and colors
2. Weights: seven strips, one per weight
3. Try it: an editable text, the four axes and the alternates
4. Inside: a letter split into the parts it was drawn with, and every character
5. Languages: search, sample phrase and request
6. Ligatures: real code and the full list
7. Icons: search and request
8. Install: for people or for agents
9. Ending: code, version, license and the name at full width

The 404 is the same building with nobody home.

## Audience and voice

People who write code. Short, technical, direct sentences without superlatives. The page speaks six languages (EN PT ES FR DE RU) and always opens in English. Tags and code stay as they are (`wght`, `calt`).

## Mood

Industrial, technical, precise. Never: a generic SaaS page, neon, retro science fiction, fake device panels.

## Brand

- No logo: the name set in the font is the mark. The favicon is a wall with one lit window.
- One typeface on the whole page, Ancolia Mono.
- Four flat color themes, chosen by color alone. No gradients, shadows or textures.
- Everything is square, like the drawing.

## Rules

- One margin for the whole page (`--edge`). Large letters line up by their ink, not by their cell.
- Code is always colored, and samples are ones anyone recognizes.
- Every block to copy has the same shape: "Copy" at the bottom right, inside the box.
- Motion only answers the visitor, except for the lights of the opening.
- On phones, controls take the full width in equal parts, and the name in the opening is centered.

## Constraints

- Phones (390 px) and computers (1440 px).
- WCAG AA; anything that can be dragged also works with the keyboard; respect `prefers-reduced-motion`.
- Body text of 16 px or more.
