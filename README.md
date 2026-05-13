# gif-bg-remover

Remove a green-chroma background from an animated GIF and output a transparent GIF, ready to overlay on video.

## Setup

```sh
python3 -m venv .venv
.venv/bin/pip install Pillow numpy
```

## Usage

```sh
./bg-remover gif_input.gif gif_output.gif
```

The `bg-remover` wrapper invokes `bg-remover.py` against `.venv/bin/python3`.

## Example

```sh
./bg-remover gif_subscribe.gif gif_subscribe_transparent.gif
```

`gif_subscribe.gif` is included as a sample input (green-screen "Follow" button with an animated pointer).

## Tuning

GIF transparency is 1-bit — every pixel is either fully visible or fully transparent, so anti-aliased edges may show a faint green halo. If you see one, lower the `tolerance=80` default in `bg-remover.py` (e.g. to `40`) to bite further into the green fringe; raise it to be more conservative.
