AI Photo Studio — Video Editor Timeline Update

UPLOAD THE COMPLETE UPDATE TO YOUR GITHUB PAGES REPOSITORY ROOT.
Do not upload only selected files. Keep all folders and filenames exactly as supplied:
- index.html
- sw.js
- manifest.webmanifest
- app-icon.svg
- icons/ (all three app icons)
- background-assets/ (complete folder)
- video-templates/ (complete folder; required for the ready-made video clips)
- scripts.js (included for compatibility with this package; keep it)

Before replacing files, download a backup of your current repository. Replace the matching files and upload the complete folders. Keep the folder names exactly the same. GitHub Pages should deploy from the same branch/folder currently configured in Settings > Pages.

VIDEO EDITOR:
- Upload multiple videos, and insert photos/videos after the selected clip.
- Drag across a clip in the timeline to select a range, then press Ctrl+X to remove that range.
- Use “Cut Selected Clip” to split the selected video at its current playhead position.
- Photos and videos can be mixed in the main sequence and moved left/right.
- Add multiple audio files to the separate audio track. Set each audio clip's Start (sec) value to position it anywhere in the exported video timeline. Audio clips are mixed during export when the browser supports Web Audio and MediaRecorder.
- Audio preview button previews an individual audio file. Full multi-audio mix is applied during export.

NOTES:
- Use an up-to-date Chrome or Edge browser.
- MP4 export may require an internet connection for the FFmpeg conversion library. If conversion is unavailable, the editor offers a WebM fallback.
- AI/background features may require internet access.
- Test the deployed site after upload. Browser codec support and device memory can affect large video exports.

PRO TIMELINE / AUDIO UPGRADE (added in this package):
- Timeline zoom control scales clip widths from 50% to 300%.
- Selected clips can be assigned Fade or Dissolve-style fade transitions with configurable duration (0–3 sec); fade-in/fade-out is included in export rendering.
- Studio Reverb presets: Clean/Off, Small Room, Studio Hall, Large Hall.
- Reverb Wet Mix and overall audio volume controls are applied to the exported audio mix.
- Transition and reverb options are browser-side effects; test with a short project first.
