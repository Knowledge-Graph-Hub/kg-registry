# Home-page logo

The rotating three-node graph on the KG-Registry home page is a static, self-animating SVG
(`_includes/network-logo.svg`), inlined into `index.html`. It turns with CSS `@keyframes`, so
the page needs no JavaScript library to draw it. A few lines in `_includes/scripts.html` attach
the click-for-a-joke behaviour to its nodes.

The SVG is generated with [svgoat](https://github.com/LucaCappelletti94/svgoat) from the files
here:

- `project.toml`: the svgoat project.
- `theme.toml`: colours. `ink` is the node fill, `paper` the node rim, `edge` the edges. A page
  can override any of them with the CSS variables `--svgoat-ink`, `--svgoat-paper` and
  `--svgoat-edge`.
- `assets/graph.svg`: the drawing. Each node is a `part-nN` group with an `anchor-pivot-nN`
  marker at its centre, so it can swell in place.
- `scenes/logo.toml`: the motion. One turn every 12 s; each node swells as it passes the top.

To change the logo, edit those files and run:

```bash
util/logo/build.sh                 # clones svgoat at the pinned commit and builds it
util/logo/build.sh ~/src/svgoat    # or use an existing checkout
```

This needs a Rust toolchain (`cargo`). Commit the regenerated `_includes/network-logo.svg`; the
Jekyll build only includes that file and never runs svgoat.

The click handlers find nodes by the ids svgoat writes (`svgoat-kglogo--g--part-n1` and so on),
so keep the scene id `kglogo`, the instance id `g` and the part names `n1`–`n3`, or update the
selector in `_includes/scripts.html` to match.
