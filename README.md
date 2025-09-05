# Hacker News Scraper

A Python script to scrape the front page of Hacker News and extract the top 30 news stories.

## Features

- Scrapes the top stories from Hacker News
- Extracts key information including:
  - Rank
  - Title and link
  - Site domain
  - Score
  - User
  - Publication time (human-readable and Unix timestamp)
  - Comment count

## Requirements

- Python 3.12+
- requests
- beautifulsoup4

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   ```

2. Install dependencies:
   ```
   pip install requests beautifulsoup4
   ```

## Usage

Run the script:
```
python hello.py
```

The script will output the scraped news stories to the console.

## Example Output

```
正在抓取 Hacker News 首页数据...
成功抓取 30 条新闻。

排名: 1
标题: Example News Title
链接: https://example.com
站点: example.com
分数: 123
发布者: username
时间: 3 hours ago (Unix时间戳: 1725549876)
评论数: 45
--------------------------------------------------
```