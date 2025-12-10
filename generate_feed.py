#!/usr/bin/env python3
import os
import glob
from datetime import datetime
from email.utils import formatdate

# Configuration
PODCAST_TITLE = "English Vocabulary Podcast"
PODCAST_DESCRIPTION = "Learn English vocabulary with audio episodes"
PODCAST_LINK = "https://mura303.github.io/podcaster/"
PODCAST_LANGUAGE = "en"
PODCAST_AUTHOR = "mura303"
PODCAST_EMAIL = "podcast@example.com"
PODCAST_CATEGORY = "Education"
PODCAST_IMAGE = "https://mura303.github.io/podcaster/podcast-cover.jpg"

def get_mp3_files():
    """Get all MP3 files from the mp3 directory"""
    mp3_files = glob.glob("mp3/*.mp3")
    # Sort by filename
    mp3_files.sort()
    return mp3_files

def extract_title_from_filename(filename):
    """Extract title from filename like 'abandon_S01E36_91008ms.mp3'"""
    basename = os.path.basename(filename)
    # Remove .mp3 extension
    name = basename.replace('.mp3', '')
    # Split by underscore
    parts = name.split('_')
    if len(parts) >= 3:
        word = parts[0].replace('_', ' ').title()
        episode = parts[1]
        return f"{word} - {episode}"
    return name.replace('_', ' ').title()

def get_file_size(filepath):
    """Get file size in bytes"""
    return os.path.getsize(filepath)

def generate_rss():
    """Generate RSS feed for podcast"""
    mp3_files = get_mp3_files()

    rss = '<?xml version="1.0" encoding="UTF-8"?>\n'
    rss += '<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom">\n'
    rss += '<channel>\n'
    rss += f'  <title>{PODCAST_TITLE}</title>\n'
    rss += f'  <link>{PODCAST_LINK}</link>\n'
    rss += f'  <atom:link href="{PODCAST_LINK}feed.xml" rel="self" type="application/rss+xml"/>\n'
    rss += f'  <description>{PODCAST_DESCRIPTION}</description>\n'
    rss += f'  <language>{PODCAST_LANGUAGE}</language>\n'
    rss += f'  <itunes:author>{PODCAST_AUTHOR}</itunes:author>\n'
    rss += f'  <itunes:email>{PODCAST_EMAIL}</itunes:email>\n'
    rss += f'  <itunes:category text="{PODCAST_CATEGORY}"/>\n'
    rss += f'  <itunes:image href="{PODCAST_IMAGE}"/>\n'
    rss += f'  <itunes:explicit>no</itunes:explicit>\n'

    # Add items (episodes)
    for idx, mp3_file in enumerate(reversed(mp3_files), 1):
        title = extract_title_from_filename(mp3_file)
        file_size = get_file_size(mp3_file)
        # Use file modification time
        mtime = os.path.getmtime(mp3_file)
        pub_date = formatdate(mtime, usegmt=True)

        # Convert Windows path to URL path
        mp3_url = PODCAST_LINK + mp3_file.replace('\\', '/')

        rss += '  <item>\n'
        rss += f'    <title>{title}</title>\n'
        rss += f'    <itunes:title>{title}</itunes:title>\n'
        rss += f'    <description>Episode: {title}</description>\n'
        rss += f'    <itunes:summary>Episode: {title}</itunes:summary>\n'
        rss += f'    <enclosure url="{mp3_url}" length="{file_size}" type="audio/mpeg"/>\n'
        rss += f'    <guid>{mp3_url}</guid>\n'
        rss += f'    <pubDate>{pub_date}</pubDate>\n'
        rss += f'    <itunes:duration>00:01:00</itunes:duration>\n'
        rss += '  </item>\n'

    rss += '</channel>\n'
    rss += '</rss>\n'

    return rss

if __name__ == '__main__':
    rss_content = generate_rss()
    with open('feed.xml', 'w', encoding='utf-8') as f:
        f.write(rss_content)
    print(f"RSS feed generated successfully! Total episodes: {len(get_mp3_files())}")
