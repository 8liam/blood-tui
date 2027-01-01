# Pulse

A system monitor that draws your computer as a beating heart, in the terminal. Built with [btui](../../README.md).

![Pulse in demo mode: a build starts, its vessel turns hot and the heart speeds up](media/pulse.gif)

The heart beats faster as the CPU gets busier. Each vessel is an app with all its processes. Blood runs faster and hotter with more CPU, and a wider vessel holds more memory. An app that suddenly gets busy flashes, and one that ends fades away.

## Run it

It needs macOS, [Blood](https://github.com/anomalyco/blood) 0.0.28 and a terminal with 24-bit color, 60 by 18 cells or larger. From the root of this repository:

```console
$ blood run --release pulse.main
```

`blood build --release pulse.main -o pulse` makes a program you can keep. It takes three options:

- `--demo` shows a made-up computer with a build that starts after 6 seconds. The screen says "DEMO: made-up data" for as long as it runs.
- `--once` prints one look as text and exits.
- `--help` lists the options.

If `blood` isn't installed, `tools/toolchain.sh` downloads the right version into `.tools/` and prints its folder.

## Keys

| Key | What it does |
| --- | --- |
| arrows, or `h` `j` `k` `l` | pick a vessel and open its details |
| `t` | switch between the vessels and a table of every process |
| `c` `m` `n` `p` | sort the table by CPU, memory, name or pid. Again turns it around |
| `/` | filter by name or pid |
| space | hold the numbers still |
| `?` | explain the picture |
| Esc | go back a step, and quit from the last one |
| `q` | quit |

The mouse does the same: point at a vessel to see it, click to keep it, click a column's header to sort. Nothing needs the mouse.

![Pulse while the demo's build keeps eight processes busy](media/pulse.png)

## What the numbers are

Everything outside `--demo` is read from the running system, once a second. Pulse only reads. It can't end a process, needs no `sudo`, asks for no permission and opens no connection.

- CPU for an app is a share of one core, as `top` counts it, so eight busy cores are 800%. The number on the heart is the share of all cores together.
- Memory for your own processes is the footprint that Activity Monitor shows. For other users' processes, such as the system's, it's resident memory, which counts shared pages too.
- macOS keeps the CPU time of other users' processes from a normal user. Pulse asks `/bin/ps` for those every 3 seconds, so they move more slowly.
- "kernel" is an estimate: the machine's CPU minus that of every process. It holds the kernel's own work, and processes that ended between two looks.
- "others" adds up the apps without a vessel. A window has room for 6 to 16 vessels.

The way it reads processes comes from [Venogram](https://github.com/8liam/venogram).

## What it costs

Measured on a 12-core Apple silicon Mac in a pseudo-terminal, one run at a time, 4 to 8 seconds each, after a second to settle. The Mac was quiet, so macOS ran Pulse on a slow clock of about 1 GHz. In an earlier run that macOS gave 4.4 GHz, the demo's build at 120x36 took 2.3% of a core. Instructions a frame hardly depend on the clock, so compare those.

| Window | What was on | Frames a second | CPU, of one core at 1 GHz | Instructions a frame |
| --- | --- | --- | --- | --- |
| 80x24 | demo, quiet | 60.0 | 2.5% | 1.4 million |
| 80x24 | demo, build | 60.0 | 3.9% | 2.2 million |
| 120x36 | demo, quiet | 60.0 | 5.4% | 3.5 million |
| 120x36 | demo, build | 60.0 | 9.7% | 5.9 million |
| 200x60 | demo, quiet | 60.0 | 15.1% | 10.3 million |
| 200x60 | demo, build | 59.8 | 18.7% | 12.1 million |
| 120x36 | this Mac, about 660 processes | 59.9 | 9.0% | 4.9 million |
| 120x36 | the same, as a table | 59.8 | 2.1% | 1.2 million |
| 120x36 | the same, in an unfocused window | 22.3 | 5.2% | 6.8 million |

Your terminal works too: a 120x36 window gets 0.6 to 1.3 MB a second to draw. The `ps` that runs every 3 seconds adds about 6 ms of CPU each time and isn't in the table. Memory stayed under 7 MB over a minute.

The trace and the words move on every frame. The heart and the vessels are painted on every second frame while the heart is slower than 100 beats a minute or the window is very large, and about 11 times a second while another window has the focus.

`blood run --release pulse.bench.main` times a frame without a terminal. [`tools/film.py`](tools/film.py) runs Pulse in a pseudo-terminal, prints the numbers, and makes the pictures on this page.

## What doesn't work yet

- Linux. `--demo` is written to run there, and the live view stops with a message, but neither has been tried on a Linux machine.
- Disk, network, GPU and temperature aren't shown.
- A terminal with fewer colors gets the nearest ones, and the glow shows bands.

## Test it

```console
$ blood test pulse
```
