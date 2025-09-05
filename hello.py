import requests
from bs4 import BeautifulSoup
import re
from datetime import datetime

def scrape_hacker_news():
    """
    从 Hacker News 首页抓取前30条新闻数据。
    """
    url = "https://news.ycombinator.com/"
    
    # 发送 HTTP 请求
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # 如果请求失败，会抛出异常
    except requests.RequestException as e:
        print(f"请求失败: {e}")
        return []

    # 使用 BeautifulSoup 解析 HTML
    soup = BeautifulSoup(response.text, 'html.parser')

    # 存储抓取结果的列表
    stories = []

    # 查找所有 class 为 "athing submission" 的 tr 元素
    story_rows = soup.find_all('tr', class_='athing submission')
    
    for row in story_rows:
        story = {}
        
        # 1. 抓取排名 (Rank)
        rank_span = row.find('span', class_='rank')
        story['rank'] = int(rank_span.get_text(strip=True).rstrip('.')) if rank_span else None
        
        # 2. 抓取标题和链接
        title_element = row.find('span', class_='titleline').find('a') if row.find('span', class_='titleline') else None
        if title_element:
            story['title'] = title_element.get_text(strip=True)
            story['url'] = title_element['href']
        else:
            story['title'] = 'No Title'
            story['url'] = None
        
        # 3. 抓取站点域名
        site_element = row.find('span', class_='sitestr')
        story['site'] = site_element.get_text(strip=True) if site_element else 'news.ycombinator.com'
        
        # 4. 在紧随其后的 tr 中查找子信息 (分数、用户、时间、评论)
        sub_info_row = row.find_next_sibling('tr')
        if sub_info_row:
            sub_info = sub_info_row.find('span', class_='subline')
            if sub_info:
                # 5. 抓取分数
                score_span = sub_info.find('span', class_='score')
                story['score'] = int(re.search(r'\d+', score_span.get_text()).group()) if score_span else 0
                
                # 6. 抓取发布者
                user_a = sub_info.find('a', class_='hnuser')
                story['user'] = user_a.get_text(strip=True) if user_a else 'Unknown'
                
                # 7. 抓取发布时间 (Unix 时间戳)
                age_span = sub_info.find('span', class_='age')
                if age_span and age_span.find('a'):
                    age_link = age_span.find('a')
                    title_attr = age_link.get('title') if age_link else None
                    # 从 title 属性中提取 Unix 时间戳
                    if title_attr:
                        timestamp_match = re.search(r'(\d+)', title_attr)
                        story['timestamp'] = int(timestamp_match.group(1)) if timestamp_match else None
                    else:
                        story['timestamp'] = None
                    # 转换为可读时间
                    story['time_ago'] = age_link.get_text(strip=True) if age_link else 'Unknown'
                else:
                    story['timestamp'] = None
                    story['time_ago'] = 'Unknown'
                
                # 8. 抓取评论数
                comment_link = sub_info.find_all('a')[-1]  # 最后一个 a 标签通常是评论链接
                if comment_link and 'comments' in comment_link.get_text():
                    comment_text = comment_link.get_text(strip=True)
                    comment_count_match = re.search(r'(\d+)', comment_text)
                    story['comments'] = int(comment_count_match.group(1)) if comment_count_match else 0
                else:
                    # 如果没有评论链接，检查文本是否包含 "discuss"
                    if 'discuss' in sub_info.get_text():
                        story['comments'] = 0
                    else:
                        story['comments'] = None
            else:
                # 如果没有 subline，可能是 "More" 或广告
                continue
        else:
            continue
        
        stories.append(story)
    
    return stories

# --- 主程序 ---
if __name__ == "__main__":
    print("正在抓取 Hacker News 首页数据...")
    news_stories = scrape_hacker_news()
    
    if news_stories:
        print(f"成功抓取 {len(news_stories)} 条新闻。\n")
        
        # 打印结果
        for story in news_stories:
            print(f"排名: {story['rank']}")
            print(f"标题: {story['title']}")
            print(f"链接: {story['url']}")
            print(f"站点: {story['site']}")
            print(f"分数: {story['score']}")
            print(f"发布者: {story['user']}")
            print(f"时间: {story['time_ago']} (Unix时间戳: {story['timestamp']})")
            print(f"评论数: {story['comments']}")
            print("-" * 50)
    else:
        print("未能抓取到任何数据。")