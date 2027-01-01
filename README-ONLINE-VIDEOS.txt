ONLINE REAL VIDEO CLIPS UPDATE

The Video Templates Gallery now includes an Online Real Stock Videos panel.
It uses the Pixabay Video API and requires the site owner to paste a Pixabay API key.

How to use:
1. Open the Video Editor.
2. Under the category buttons, find Online Real Stock Videos.
3. Paste your Pixabay API key and press Load Online Videos.
4. Select a category (All, YouTube, Instagram, Intro & Outro, Gaming, Corporate, Slideshows, Celebrations, Nature).
5. Press Preview to play an online clip in the main preview, or Add to Timeline to insert it.

Important:
- The existing local sample clips and uploaded videos are preserved.
- This feature cannot fetch online clips until a valid Pixabay API key is entered.
- The API key is used in the visitor's browser and is visible to anyone who can inspect the page. For a public commercial site, use a server-side proxy/backend to protect the key.
- Pixabay results and availability depend on Pixabay's API, terms, network access, and rate limits.
- Adding a remote clip to the timeline requires the browser to permit downloading that media URL. If blocked, Preview may still work.
- This does not provide unrestricted or unlimited video downloads.


SECURE MODE: Frontend now calls the Cloudflare Worker URL. See SECURE-ONLINE-VIDEO-SETUP.txt and cloudflare-worker.js. The Pixabay API key is stored as a Worker secret, not in the public frontend.
