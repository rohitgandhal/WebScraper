# 🌐 Python Web Scraper

A powerful Python-based web scraper that extracts and organizes website content into structured files and directories. The scraper allows users to collect links, text, images, videos, iframe sources, and custom HTML elements from any accessible webpage using BeautifulSoup and Requests.

## 🚀 Features

- Extract complete webpage HTML source
- Collect internal and external links from anchor tags
- Extract text from paragraph tags
- Download images or save image URLs
- Extract video source links
- Extract iframe source links
- Perform specialized searches using HTML tags, IDs, or classes
- Automatically organize scraped data into structured folders
- Supports dynamic User-Agent generation

## 🛠️ Technologies Used

- Python
- Requests
- BeautifulSoup4
- Fake UserAgent
- urllib.parse
- OS Module

## 📂 Output Structure

The scraper automatically creates a directory structure for each scraped website and stores extracted data in separate folders:

- Horoscope
- Anchor Tags
- Paragraph Tags
- Images
  - Downloaded Images
  - Image Tags
- Video Tags
- Iframe Tags
- Specialized Search

## 📖 How It Works

1. Enter the target website URL.
2. The scraper validates the website connection.
3. Choose an extraction option from the menu.
4. Extracted data is saved locally in organized folders.
5. Repeat operations as needed without reconnecting to the website.

## 🎯 Use Cases

- Web content analysis
- Data collection and research
- Link auditing
- Media extraction
- HTML structure inspection
- Educational purposes and learning web scraping

## ⚠️ Disclaimer

This project is intended for educational and research purposes only. Always respect website terms of service, robots.txt rules, and applicable laws when scraping web content.
