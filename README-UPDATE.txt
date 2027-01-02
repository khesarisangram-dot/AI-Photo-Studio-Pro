AI Photo Studio – Complete Update

Updated from the supplied AI Photo Studio project.

Included updates:
- Removed the visible 10-item Water Lily Pond design gallery and the Water Lily Portrait card.
- Added 10 realistic photo background templates: Flower Field HD, Purple Flower Garden, White Flower Garden, Real Tulip Garden, Royal Wedding Place, Blue Lagoon, Outdoor Mandap, Taj Mahal Garden, Temple Garden HD, and Royal Wedding Palace HD. The included background images are mostly 2000px wide or larger.
- Added a Clipchamp-inspired video template gallery layout with category filters and search, using the eight MP4 clips already included in the project.
- Added quick title presets for YouTube Intro, Vlog, News, Gaming, Wedding, and Birthday.
- Text/photo overlay track chips can be dragged to change start time; the right edge can be dragged to change duration.
- Added a photo sharpening control (0–2) for mild unsharp-mask sharpening. It cannot restore detail absent from a very blurry/low-resolution original.
- Updated service-worker cache name so browsers can fetch the new app shell.

Important limitations:
- The video gallery categories organize the eight supplied stock video clips; this is not a full commercial Clipchamp template library with complete multi-scene licensed sequences.
- AI image transformation still requires Hugging Face Inference Providers access and available credits. A local code change cannot bypass provider billing.
- Full-body recovery is not possible when the original uploaded image has already cropped off body parts; that requires generative outpainting.
- Sharpening improves edge contrast but cannot recreate missing image detail.

Install/update:
1. Back up the current GitHub Pages project.
2. Extract this ZIP and upload/replace the project files while keeping the folder structure.
3. Commit/publish the changes.
4. Refresh the site. If the old version remains cached, close the PWA/browser tab and reopen it, or clear the site's cached data once.

Background clarity correction (this update):
- Improved the existing ten requested background images with mild sharpening, contrast and color correction.
- Removed the baked-in title strip from the affected garden/temple/wedding image files while preserving their original filenames and template links.
- No new background designs were added and no template names were changed.
- Sharpening can improve edge clarity but cannot recreate detail that was never present in a source image.


GOOGLE AI BACKGROUND REMOVER UPDATE (2027-01-02)
- Primary model: Google AI Edge MediaPipe Selfie Multiclass 256x256.
- Uses confidence classes: background, hair, body skin, face skin, clothes, accessories.
- Keeps the largest connected foreground person region to reduce small background people/objects.
- If Google model loading fails, the existing advanced matting fallback is attempted.
- First run requires internet to download the Google model and MediaPipe runtime.
- Actual quality still depends on source photo, lighting, pose, occlusion and device/browser.


Fine Hair & Edge AI update (2027-01-02):
- The browser-based @imgly/background-removal matting engine is now tried first for finer hair and portrait edges.
- Google MediaPipe Selfie Multiclass is kept as a fallback if the matting engine cannot load.
- No Pixelcut API key is used and no Pixelcut service is connected. The first run needs internet to download model assets.
- Licensing check required before public/commercial deployment: @imgly/background-removal is distributed under AGPL-3.0 (check the package's current license and obligations; obtain a commercial license if needed).
