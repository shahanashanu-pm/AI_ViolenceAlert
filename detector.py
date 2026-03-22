# Demo Assets

Place your demo GIF here as `demo_preview.gif`.

## How to record a demo GIF

1. Run the pipeline on a test video:
   ```bash
   python src/pipeline.py --source demo/sample_video.mp4
   ```

2. Record the window using [Peek](https://github.com/phw/peek) (Linux),
   [ScreenToGif](https://www.screentogif.com/) (Windows), or QuickTime (Mac).

3. Save as `demo/demo_preview.gif` — this is what shows in the README.

## Sample test video

You can use any Creative Commons surveillance footage from:
- https://pixabay.com/videos/ (search "cctv" or "crowd")

Or use your webcam: `python src/pipeline.py --source 0`
