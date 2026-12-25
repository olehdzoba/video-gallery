# Video Gallery

A dead-simple static video gallery. One script makes short previews of your videos, the other builds an HTML page that shows them.

Each preview is silent and made of five 3-second clips, taken from around 10%, 30%, 50%, 70% and 90% of the video.

<!-- [See demo here.](https://video-gallery-demo.olehdzoba.dev) -->

## Requirements

- Python 3.6+ (no extra packages)
- `ffmpeg` and `ffprobe` on your `PATH`

## Usage

Run all commands from the project root.

1. Put your `.mp4` files in `videos/`.

2. Generate the previews:

   ```bash
   python make-previews.py
   ```

3. Build the page:

   ```bash
   python make-html.py
   ```

4. Open `index.html` in your browser.

## Notes

- Titles come from filenames: `my-summer-trip.mp4` becomes "My Summer Trip".
- Making previews has only been tested on `.mp4` files.
- If you replace a video but keep its name, run with `--all` or delete its old preview.
- `index.html` is overwritten on every build, so make layout changes in `template.html`.

## TODO

- [ ] make-previews.py: Add an option to prune previews of videos that are no longer present in `videos/`.
- [ ] make-previews.py: Add support for more video file formats.
