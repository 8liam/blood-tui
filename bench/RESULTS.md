# Measured

macOS-27.0.1, arm64, Node v26.15.1. 30 runs for starts, 5 for the rest: the median, then the least and the most. Load when it began: 2.5.

## Time to the first frame, 120x40

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| hello | 1.94 ms (1.70 to 2.11) | 2.02 ms (1.79 to 2.19) | 71.90 ms (70.73 to 73.80) | 1.04x less |
| chat | 1.97 ms (1.71 to 2.12) | 2.02 ms (1.82 to 2.20) | 71.42 ms (70.08 to 73.11) | 1.03x less |
| table-10k | 2.31 ms (2.07 to 2.93) | 2.44 ms (2.24 to 3.12) | 73.02 ms (71.95 to 87.76) | 1.06x less |

## Start to exit after one frame, 200x60

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| hello | 2.18 ms (1.99 to 2.42) | 2.47 ms (2.20 to 2.67) | 74.07 ms (72.90 to 77.33) | 1.13x less |

## Memory while idle

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| hello | 2.7 MB (2.7 to 2.7) | 3.7 MB (3.6 to 3.7) | 101.1 MB (100.4 to 102.6) | 1.38x less |
| chat | 2.8 MB (2.8 to 2.8) | 4.0 MB (3.9 to 4.0) | 101.2 MB (100.2 to 101.4) | 1.41x less |
| table-10k | 4.3 MB (4.3 to 4.3) | 5.6 MB (5.6 to 5.7) | 102.3 MB (101.9 to 102.6) | 1.31x less |

## CPU while idle, over 2 s

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| hello | 0.0 % (0.0 to 0.0) | 0.0 % (0.0 to 0.0) | 0.0 % (0.0 to 0.0) | same |
| chat | 0.0 % (0.0 to 0.0) | 0.0 % (0.0 to 0.0) | 0.0 % (0.0 to 0.0) | same |
| table-10k | 0.0 % (0.0 to 0.0) | 0.0 % (0.0 to 0.0) | 0.0 % (0.0 to 0.0) | same |

## CPU while drawing at 60 frames a second, over 2 s

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| animation | 1.0 % (1.0 to 1.0) | 1.0 % (1.0 to 1.0) | 3.0 % (2.5 to 3.5) | same |
| stream-10k | 1.0 % (1.0 to 1.0) | 1.5 % (1.0 to 1.5) | 3.0 % (3.0 to 3.0) | 1.50x less |

## Memory while drawing

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| animation | 2.6 MB (2.6 to 2.6) | 3.4 MB (3.4 to 3.4) | 102.8 MB (102.6 to 103.0) | 1.32x less |
| stream-10k | 3.0 MB (3.0 to 3.0) | 4.1 MB (4.1 to 4.1) | 103.1 MB (102.2 to 104.4) | 1.38x less |

## One frame of 10,000 rows scrolling, 120x40, drawn and compared

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| p50 | 12.6 us (12.5 to 14.7) | 15.0 us (15.0 to 15.0) | 25.8 us (25.7 to 25.9) | 1.19x less |
| p95 | 12.8 us (12.6 to 17.7) | 15.0 us (15.0 to 15.0) | 30.5 us (30.3 to 31.0) | 1.18x less |

## One frame of a chat, 200x60, drawn and compared

| | btui | upstream, scriptc | upstream, Node | btui against scriptc |
|---|---:|---:|---:|---|
| typing (one cell changes) | 40.3 us (40.2 to 44.1) | 65.1 us (64.6 to 67.1) | 106.2 us (105.6 to 106.3) | 1.61x less |
| scrolling (every row) | 85.5 us (85.3 to 85.9) | 124.8 us (124.4 to 125.4) | 184.8 us (183.9 to 185.8) | 1.46x less |
| unchanged | 36.9 us (36.9 to 37.3) | 62.8 us (62.4 to 63.8) | 102.1 us (101.7 to 102.4) | 1.70x less |

## Size on disk

| | btui | upstream, scriptc, stripped | btui against scriptc |
|---|---:|---:|---|
| hello | 1.12 MB | 1.71 MB | 1.53x less |
| chat | 1.25 MB | 1.99 MB | 1.59x less |
| table-10k | 1.10 MB | 1.63 MB | 1.48x less |
