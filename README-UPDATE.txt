AI Photo Studio – Update Notes

Changes applied:
- Removed the complete “🌸 Premium Realistic Photo Templates – HD” panel from Photo Editor, including its template cards and extra spacing. Other Photo Editor galleries remain.
- Applied mild sharpness, contrast and colour enhancement to the bundled white/purple flower, tulip, blue lagoon, wedding mandap, royal wedding palace, Taj Mahal and temple garden images. Existing filenames and template links are preserved. A zero-byte Royal Palace Estate asset was restored using the bundled Royal Wedding Palace image so the gallery link no longer points to an empty file. Sharpening cannot recreate details missing from the source images.
- QR Code Scanner displays scanned content and shows an “Open Website” link only for valid HTTP/HTTPS URLs. The user must click the link; other content is not opened automatically. Camera scan and QR image upload remain.
- The existing Video Editor includes a multi-clip timeline, photo/video insertion, audio track, trim/split/reorder, transitions, text/photo overlay tracks, title presets and browser export. The template gallery uses the eight supplied MP4 clips; it is not a full multi-scene commercial template library.

Limitations:
- Hosted AI image transformation still depends on the configured provider account, token, access and available credits. Local code cannot bypass provider billing.
- Video export uses browser MediaRecorder; MP4 conversion may require a browser-downloaded FFmpeg module and can be slow on lower-memory devices.
- Sharpening cannot restore detail absent from a low-resolution or heavily blurred source.

Deployment:
Upload the complete extracted folder structure to the GitHub Pages project and publish. Keep background-assets/, video-templates/, icons/, manifest.webmanifest and sw.js together with index.html.
