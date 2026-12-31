# Measured

macOS-27.0.1, arm64, Node v26.15.1. 30 runs for starts, 5 for the rest: the median, then the least and the most. Load when it began: 2.5.

## Time to the first frame, 120x40

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| hello | 1.95 ms (1.72 to 290.66) | 1.99 ms (1.79 to 299.35) | 71.70 ms (70.45 to 80.30) | 1.02x less |
| chat | 1.92 ms (1.72 to 302.87) | 2.05 ms (1.83 to 298.14) | 71.45 ms (70.30 to 79.52) | 1.06x less |
| table-10k | 2.30 ms (2.07 to 306.10) | 2.42 ms (2.22 to 300.38) | 73.10 ms (70.82 to 78.70) | 1.05x less |

## Start to exit after one frame, 200x60

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| hello | 2.16 ms (1.92 to 2.35) | 2.47 ms (2.24 to 2.80) | 73.65 ms (71.72 to 75.31) | 1.14x less |

## Memory while idle

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| hello | 2.7 MB (2.6 to 2.7) | 3.6 MB (3.6 to 3.7) | 100.9 MB (100.5 to 102.4) | 1.37x less |
| chat | 2.8 MB (2.8 to 2.8) | 4.0 MB (3.9 to 4.0) | 100.8 MB (100.7 to 101.6) | 1.41x less |
| table-10k | 4.3 MB (4.3 to 4.3) | 5.6 MB (5.6 to 5.7) | 102.1 MB (101.4 to 102.3) | 1.31x less |

## CPU while idle, over 2 s

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| hello | 0.0 % (0.0 to 0.0) | 0.0 % (0.0 to 0.0) | 0.0 % (0.0 to 0.0) | same |
| chat | 0.0 % (0.0 to 0.0) | 0.0 % (0.0 to 0.0) | 0.0 % (0.0 to 0.0) | same |
| table-10k | 0.0 % (0.0 to 0.0) | 0.0 % (0.0 to 0.0) | 0.0 % (0.0 to 0.0) | same |

## CPU while drawing at 60 frames a second, over 2 s

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| animation | 1.0 % (0.5 to 1.0) | 1.0 % (1.0 to 1.0) | 3.0 % (3.0 to 3.5) | 1.00x less |
| stream-10k | 1.0 % (0.5 to 1.0) | 1.5 % (1.0 to 1.5) | 3.0 % (2.5 to 3.0) | 1.50x less |

## Memory while drawing

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| animation | 2.6 MB (2.6 to 2.6) | 3.4 MB (3.4 to 3.4) | 103.0 MB (102.7 to 104.4) | 1.31x less |
| stream-10k | 3.0 MB (3.0 to 3.0) | 4.1 MB (4.1 to 4.2) | 102.7 MB (102.1 to 103.1) | 1.38x less |

## One frame of 10,000 rows scrolling, 120x40, drawn and compared

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| p50 | 12.5 us (12.5 to 14.8) | 15.0 us (15.0 to 15.0) | 25.7 us (25.7 to 25.8) | 1.20x less |
| p95 | 12.6 us (12.6 to 17.8) | 15.0 us (15.0 to 15.0) | 30.8 us (30.4 to 30.9) | 1.19x less |

## One frame of a chat, 200x60, drawn and compared

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| typing (one cell changes) | 40.7 us (40.3 to 41.0) | 65.0 us (64.9 to 65.3) | 106.2 us (106.1 to 107.1) | 1.60x less |
| scrolling (every row) | 85.2 us (84.3 to 85.8) | 125.1 us (124.9 to 125.3) | 185.1 us (184.8 to 186.2) | 1.47x less |
| unchanged | 37.3 us (36.9 to 37.6) | 62.9 us (62.6 to 63.0) | 102.1 us (101.4 to 102.7) | 1.69x less |

## Size on disk

| | btui | upstream, scriptc, stripped | btui against scriptc |
|---|---:|---:|---|
| hello | 1.12 MB | 1.71 MB | 1.53x less |
| chat | 1.23 MB | 1.99 MB | 1.62x less |
| table-10k | 1.10 MB | 1.63 MB | 1.48x less |
