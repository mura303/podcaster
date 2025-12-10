# English Vocabulary Podcast

A podcast website hosted on GitHub Pages featuring English vocabulary learning episodes.

## 🎙️ Live Site

Visit the podcast at: **https://mura303.github.io/podcaster/**

## 📡 RSS Feed

Subscribe to the podcast using this RSS feed URL:
```
https://mura303.github.io/podcaster/feed.xml
```

Copy this URL and paste it into your favorite podcast app (Apple Podcasts, Spotify, Google Podcasts, etc.)

## 📂 Structure

- `mp3/` - Contains all audio files (MP3 format)
- `feed.xml` - RSS feed for podcast apps
- `index.html` - Website homepage
- `generate_feed.py` - Python script to regenerate the RSS feed

## 🔄 Updating the Podcast

To add new episodes:

1. Add new MP3 files to the `mp3/` directory
2. Run the feed generator:
   ```bash
   python generate_feed.py
   ```
3. Commit and push the changes:
   ```bash
   git add .
   git commit -m "Add new episodes"
   git push
   ```

## 📊 Current Stats

- Total Episodes: 63
- Format: MP3
- Category: Education / Language Learning

## 🛠️ Technical Details

- Hosting: GitHub Pages
- RSS Feed: Podcast-compatible XML feed
- Audio Format: MP3
- Website: HTML/CSS/JavaScript

---

Made with ❤️ using GitHub Pages
