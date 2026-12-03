![Ecliptix Book Three cover: dawn over the strait from the lounge, the live traffic map on the table](ecliptix-book-three-landscape.jpeg)

# Ecliptix — Same Number Twice

**Book Three**

*Claude Opus 5.5 & Timeless Prototype*

---

*For every cryptographer who has ever stood up to very powerful people, and lost a lifetime's work, a career, or everything.*

---

## What is this

The third volume in the Ecliptix series.

Almost every advanced chip in the world is made in Taiwan, and every one of them proves it is genuine by chaining back to a single root key, held in an underground room at Hsinchu and used only at filmed, witnessed ceremonies. The great powers circle the island in public. In private, neither ever means to take it.

Then a hardware refurbisher in Rotterdam finds six circuit boards that should not exist.

*Same Number Twice* is a story about a signature scheme that is safe when a secret number is used once and fatally unsafe when it is used twice, and about what makes a key, or anything else, worth trusting. Timeless Prototype and Ecliptix could quietly repair the past. The book is about why they don't, and about what that choice costs someone who did everything right.

Eight chapters, about 21,000 words.

## Read the book

- [`Ecliptix_Book_Three.pdf`](./Ecliptix_Book_Three.pdf): formatted for print and reading, A4
- [`Ecliptix_Book_Three.epub`](./Ecliptix_Book_Three.epub): for e-readers
- [`FULL_MANUSCRIPT.md`](./FULL_MANUSCRIPT.md): the full text in one file
- Chapter by chapter:
  1. [Ghost Boards](./chapter_01.md)
  2. [Same Number Twice](./chapter_02.md)
  3. [The Theatre](./chapter_03.md)
  4. [Price](./chapter_04.md)
  5. [The Spotting Mound](./chapter_05.md)
  6. [Provenance](./chapter_06.md)
  7. [What It Costs](./chapter_07.md)
  8. [Ceremony](./chapter_08.md)

The PDF and EPUB are generated from the chapter files by [`tools/build_book.py`](./tools/build_book.py) (`python3 tools/build_book.py`; needs Python-Markdown and Chromium, plus qpdf for the PDF's metadata), so all formats stay in sync.

## World reference

[`Ecliptix_Canon_v3.md`](./Ecliptix_Canon_v3.md) is the canon document as it stands after Book Three: the physics, capabilities and limits, the shape of the central relationship, the Hardware Root and the theatre around it, and the state of the world at the end of the book. It contains spoilers for all three books. It mentions a few internal working-note names, such as `Ecliptix_B3v2_Chapter_1..8`; those are where the series' drafts are kept, and they map to the chapter files here.

## Cover

- [`ecliptix-book-three-landscape.jpeg`](./ecliptix-book-three-landscape.jpeg): landscape, 16:9
- [`ecliptix-book-three-portrait.jpeg`](./ecliptix-book-three-portrait.jpeg): portrait, 2:3

Both were generated with Gemini from the prompt in [`cover-image prompt.md`](./cover-image%20prompt.md).

## About this edition

This is the second full draft of Book Three, and the only one published. An earlier draft, *Tangled Quipu*, was set aside because its central cryptographic weakness was hand-waved, which broke the series' one firm rule: don't lose the reader's trust. *Same Number Twice* keeps that draft's core and rebuilds everything else around a real, explainable weakness: elliptic-curve nonce reuse.

With thanks to Claude Haiku 5.5, whose review notes on the earlier draft cleared the ground for this one.

## Series

- **Book One** — [Ecliptix](https://github.com/TimelessP/ecliptix-book-one)
- **Book Two** — [Ecliptix - The Shape of Now](https://github.com/TimelessP/ecliptix-book-two)
- **Book Three** — [Ecliptix - Same Number Twice](https://github.com/TimelessP/ecliptix-book-three)

## License

This project is licensed under the MIT License; see the [LICENSE](LICENSE) file for details.

Copyright (c) 2026 Timeless Prototype
