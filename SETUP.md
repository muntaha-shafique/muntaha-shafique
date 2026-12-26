# Burgundy Editorial GitHub Profile — Setup Guide

Everything in this folder is ready to push to your special GitHub profile repository (`YOUR_USERNAME/YOUR_USERNAME`).

## 1. Personalize your details (1 file!)
Edit [`config.json`](./config.json) with:
- Your `github_username`, `first_name`, `last_name`, `greeting_name`, `footer_name`
- Your `terminal_handle`, `role_line`, `tagline`, `credentials_left`, `credentials_right`
- Your `avatar_path` (optional! e.g. `"my-photo.jpg"` — it gets automatically base64-embedded inside `assets/hero-banner.svg` so it always loads crisply)
- Your `social_links`, `about`, `recognition`, `projects`, `toolkit`, `certifications`

## 2. Regenerate all SVGs + README.md
Run:
```bash
python generate.py
```
Zero external Python packages are required!

## 3. Publish to your GitHub Profile
1. Create a **public** repository on GitHub whose name matches your exact GitHub username (e.g., if your username is `ali-dev`, create repo `ali-dev/ali-dev`).
2. Copy/push everything from this folder into that repo:
   ```bash
   git init
   git add .
   git commit -m "feat: add burgundy editorial GitHub profile README"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_USERNAME.git
   git push -u origin main
   ```
3. Go to **Settings → Actions → General → Workflow permissions** and select **Read and write permissions**.
4. Open the **Actions** tab → **Update Burgundy GitHub Profile Stats** → click **Run workflow**.  
   It will fetch your real GitHub contributions, stars, PRs, commits, issues, and streak — and refresh them automatically every day!

## Optional Tip
For the sleek dark wine backdrop matching the video, view GitHub in **Dark Mode** (Settings → Appearance → Dark default).
