AI Photo Studio - Combined Fix Package

Base: AI-Photo-Studio-Transformation-Fix-v2.zip

Changes in this package:
1. Video clip split is more reliable: select a clip, set Split at (seconds), then use Cut Selected Clip. If no valid playhead position is set, it safely splits at the midpoint.
2. Added separate YouTube text/title overlay track and photo/logo overlay track.
3. Added timed text, YouTube intro, Subscribe banner, Lower Third, and Vlog/News/Gaming/Wedding/Birthday title presets.
4. Photo/logo overlays are composited above the video during export, with start time and duration.
5. Added HD Edge Clean controls for edge softness, edge contraction/halo removal, and smoothing. Re-run from the original uploaded photo using Apply HD Edge Clean.
6. Improved Hugging Face billing error message for AI transformation.

Important AI Transformation note:
The FLUX.2-dev request is configured for image-to-image. The error supplied by the user was a Hugging Face billing/credits restriction (payment method verification or prepaid credits). This cannot be bypassed by changing the app code. A valid token, provider access, and available credits are still required for hosted AI generation.

How to use:
- Extract the ZIP and deploy the complete folder, not only index.html. Keep video-templates/, background-assets/, icons/, manifest.webmanifest, sw.js, and other included files together.
- For video: upload a base video, add text or photo/logo overlays, set their start and duration, preview, then export. For a cut, select a clip and set Split at (seconds), or use the playhead position, then click Cut Selected Clip.
- For Edge Clean: upload a photo, remove background, adjust edge sliders, then click Apply HD Edge Clean and download PNG.

Compatibility note:
Video export uses browser MediaRecorder and may create WebM first; MP4 conversion uses FFmpeg downloaded by the browser. Large files may be slow and need sufficient RAM and free disk/cache space.


BACKGROUND REMOVER MODE
The active remover in index.html is configured to use Google MediaPipe Selfie Multiclass only. It does not call IMG.LY or require an API key. On first use it downloads the MediaPipe runtime/model from Google's public hosting and jsDelivr, so an internet connection is required. Output quality depends on the image and the model; fine hair edges are not guaranteed to match Bria.
