AI PHOTO STUDIO — AUTOMATIC FREE TRANSFORMATION

WHAT CHANGED
- Replaced the manual external demo flow with an automatic Gradio API connection.
- The selected photo is sent directly from AI Photo Studio to your own Hugging Face ZeroGPU Space.
- The generated image returns automatically into the same page for preview/download.
- Old project files/features are retained.

ONE-TIME SETUP REQUIRED
1. Open https://huggingface.co/new-space
2. Create a PUBLIC Space, choose Gradio SDK, and select ZeroGPU hardware (legacy name: zero-a10g). Free personal accounts may only host ZeroGPU after meeting Hugging Face account eligibility requirements.
3. Upload the three files from the hf-space folder: app.py, requirements.txt, README.md.
4. Wait until the Space status becomes Running.
5. Open the running app and copy its direct app URL ending in .hf.space (not the huggingface.co/spaces repository page). Use that URL in AI Photo Studio.
6. Create a Hugging Face fine-grained token with read access to your Space/repositories. This is NOT an Inference Providers token and does not require adding Inference credits. Keep it private; enter it only into your own Studio page.
7. In AI Photo Studio, upload photo, select scene, paste the Space URL and token, then click Generate AI Transformation.

IMPORTANT LIMITS
- Free ZeroGPU has a daily quota and queue; Hugging Face currently documents 5 minutes/day for authenticated free users. Hosting eligibility may require a verified account older than 30 days. This is not unlimited.
- First generation can take longer while the model loads.
- SD-Turbo is a lightweight image-to-image model. It can change clothing/details/face and is not guaranteed to preserve exact identity.
- If ZeroGPU is unavailable on your account or Space, do not add billing without checking the current HF plan/limits.
- Never paste your token into GitHub source code or share it in screenshots.
