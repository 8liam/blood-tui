# Third-party notices

blood-tui is an unofficial port and includes or is derived from the following.

## tui

Most files in `btui/`, `launcher/` and `examples/` are ported from
[vercel-labs/tui](https://github.com/vercel-labs/tui) 0.5.3, commit
`908ff8e08622523a56d7da4afe9beafde61723d7`. They were rewritten in Blood and changed. Each one names
the file it comes from in its first line.

Copyright 2026 Vercel, Inc. Licensed under the Apache License, Version 2.0. The license is in
`LICENSE`.

This project isn't made, reviewed or endorsed by Vercel.

## Unicode Character Database

`btui/text/width_data.blood`, `btui/markdown/letter_data.blood` and the test ranges in
`btui/tests/width_ranges_tests.blood` are generated from the Unicode Character Database 17.0.0
(`EastAsianWidth.txt`, `DerivedGeneralCategory.txt`, and `emoji-data.txt`).

Copyright © 1991-2025 Unicode, Inc. All rights reserved. Distributed under the Terms of Use in
https://www.unicode.org/license.txt (Unicode License v3).

## DejaVu Sans Bold

The pixels in `examples/shared/font.blood` are DejaVu Sans Bold drawn at 10 px, as upstream's
`examples/shared/font.ts` has them. No font file is included. The font's license, with the Bitstream
Vera and Arev terms, is in `licenses/DejaVu-fonts.txt`.

## Geist Pixel

The letters of the name in `launcher/wordmark.blood` follow the shapes of Geist Pixel, as upstream's
launcher draws its own name. No font file is included. Copyright 2026 The Geist Project Authors, SIL
Open Font License 1.1: `licenses/Geist-font-OFL.txt`.

## Natural Earth

`examples/shared/land.blood` is made from Natural Earth's 1:110m coastline, which is in the public
domain.
