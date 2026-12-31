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

`btui/text/width_data.blood` and the test ranges in
`btui/tests/width_ranges_tests.blood` are generated from the Unicode Character Database 17.0.0
(`EastAsianWidth.txt`, `DerivedGeneralCategory.txt`, and `emoji-data.txt`).

Copyright © 1991-2025 Unicode, Inc. All rights reserved. Distributed under the Terms of Use in
https://www.unicode.org/license.txt (Unicode License v3).
