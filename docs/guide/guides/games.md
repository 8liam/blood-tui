# Games

btui has sprites, tilemaps, a camera, collision and a fixed step. They draw in the same frame as the components, so a game can have a score table or a dialog over it.

```blood
struct Game {
    map: btui.Tilemap
    ship: btui.Sprite
    camera: btui.Camera = .{}
    steps: btui.FixedStep
    player: btui.Body
    was: btui.Body
    gems: i64 = 0
}

fn new_game() -> Game {
    let map = btui.Tilemap.new([
        "##############",
        "#@...*...#...#",
        "#........#...#",
        "##############",
    ], [
        ("#", btui.Tile { char: .Some("█"), style: .{ fg: .Rgb(0x454545) }, solid: true }),
        (".", btui.Tile { char: .Some(" ") }),
        ("@", btui.Tile { char: .Some(" ") }),
        ("*", btui.Tile { char: .Some("◆"), style: .{ fg: .Rgb(0xf5a623) } }),
    ])
    let start = map.find("@")[0]
    let player = btui.Body { x: start.x.to_f64(), y: start.y.to_f64(), columns: 1.0, rows: 1.0 }
    Game { map, ship: btui.Sprite.new(["●"]), steps: btui.FixedStep.new(), player, was: player }
}

fn tick(mut game: Game, across: f64, seconds: f64) {
    game.was = game.player
    let _ = btui.move_body(game.map, mut game.player, across * 10.0 * seconds, 0.0)
    if btui.touches(game.map, game.player, "*") {
        for gem in game.map.find("*") { game.map.set(gem.x.to_f64(), gem.y.to_f64(), ".") }
        game.gems += 1
    }
}

fn view(mut game: Game, mut f: btui.Frame) {
    if f.unhandled_key() is .Some(key) && key.text == "q" { f.stop() }
    if !f.is_drawing() { return }

    let across: f64 = if f.is_held("right") { 1.0 } else if f.is_held("left") { -1.0 } else { 0.0 }
    let due = game.steps.due(mut f)
    let seconds = game.steps.seconds()
    for _ in 0..due { tick(mut game, across, seconds) }

    let (header, field) = btui.rows2(f.rect, 1, -1)
    let x = btui.lerp(game.was.x, game.player.x, game.steps.alpha)
    let y = game.player.y
    game.camera.follow(x, y, field.columns, field.rows, game.map)
    f.text(header.x, header.y, "Gems ${game.gems}")
    btui.draw_tilemap(mut f, game.map, field, game.camera)
    btui.draw_sprite(mut f, game.ship, field.x.to_f64() + x - game.camera.x, field.y.to_f64() + y - game.camera.y, .Some(field))
}

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        btui.run(new_game(), view, fps: 60.0, held_keys: true)?
        ()
    }
}
```

The view hears its keys, returns when it isn't drawing, runs the ticks that are due, and draws. Without the `is_drawing` line the game would do all of it again for each key.

## Test it

The clock of a test app moves only when you say so, so a game plays the same way every time:

```blood more
test "the player runs over the gem and stops at the wall" {
    let app = btui.test_app(new_game(), view, columns: 14, rows: 5)
    for _ in 0..40 {
        app.press("right")
        app.advance(50.0)
    }
    assert app.state().gems == 1
    assert app.state().player.x == 8.0
}
```

Move the clock in small steps, since one `advance` catches up 250 ms at most. `press` holds a key as a terminal without key releases does: for half a second.

## Sprites

`btui.Sprite.new(rows, palette)` makes a picture from strings. Each character draws as itself, or as the palette says. A space is transparent. A character that isn't one cell wide is left out.

```blood view
let ship = btui.Sprite.new([" ^ ", "<r>"], [
    ("r", btui.Paint { char: .Some("█"), style: .{ fg: .Rgb(0xff5f5f) } }),
    ("^", btui.Paint { style: .{ fg: .Rgb(0xffd75f) } }),
])
btui.draw_sprite(mut f, ship, 4.6, 2.0)
```

The position is a fraction and is rounded to a cell. The last argument is the rect to stay inside, the whole frame unless you give one. In a real game make the sprite once and keep it in the state.

A cell can show two pixels: draw `▀` with the upper pixel as `fg` and the lower one as `bg`. For free drawing, use a [canvas](graphics.md#canvas).

## Maps and the camera

A map is a list of strings, one character for each tile. A `Tile` says what is drawn and whether it is `solid`. A character without a tile draws as itself and isn't solid. Everything outside the map is solid.

- `map.find("@")` lists the cells that hold a character: a place to start, or the enemies.
- `map.get(x, y)` reads a tile, and `map.set(x, y, ".")` changes one.
- `map.solid(x, y)` asks about one cell.

`camera.follow(x, y, columns, rows, map)` centers a point and keeps the view inside the map. Draw the map first, then each sprite at its place minus the camera's.

## Collision

A `btui.Body` is a box in cells, with fractions. `btui.move_body` moves it across, then down, and stops it flush against solid tiles. It gives the sides it hit:

```blood test
let map = btui.Tilemap.new(["#######", "#..*..#", "#######"], [("#", btui.Tile { solid: true })])
let player = btui.Body { x: 1.0, y: 1.0, columns: 1.0, rows: 1.0 }
let hit = btui.move_body(map, mut player, 10.0, 0.0)
assert hit & btui.HIT_RIGHT != 0
assert player.x == 5.0

let drone = btui.Body { x: 4.5, y: 1.0, columns: 1.0, rows: 1.0 }
assert btui.overlaps(player, drone)
assert !btui.touches(map, player, "*")
```

A fast body doesn't pass through a thin wall. `btui.touches` finds tiles under a box, and `btui.overlaps` compares two boxes. Boxes that only share an edge don't overlap.

## A fixed step

If a game moves by `f.delta`, it plays differently on a slow machine. `btui.FixedStep` runs ticks at a fixed rate, 60 a second unless you set `rate`:

- `due(mut f)` says how many ticks this frame owes.
- `seconds()` is the length of one.
- `alpha` is how far it is to the next tick, from 0 to 1. Draw at `btui.lerp(was, now, alpha)` for smooth motion.

`due` also asks for the next frame, so an app without `fps` keeps drawing. After a stall, one frame catches up 250 ms at most. The `most` option changes that. When the game pauses, stop calling `due`, and call `reset()` before it goes on.

tui passes a `tick` callback to its fixed step. `FixedStep.update` does that here too, but its closure can't change the state that holds the `FixedStep`. Use `due` for that.
