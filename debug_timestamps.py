import requests
from bs4 import BeautifulSoup
import re

def debug_timestamp_extraction():
    """
    调试时间戳提取问题
    """
    url = "https://news.ycombinator.com/"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"请求失败: {e}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')

    # 查找所有 story 行
    story_rows = soup.find_all('tr', class_='athing submission')
    
    print(f"找到 {len(story_rows)} 个 stories")
    
    # 只检查前3个 story
    for i, row in enumerate(story_rows[:3]):
        print(f"\n=== Story {i+1} ===")
        
        # 查找对应的 subline
        sub_info_row = row.find_next_sibling('tr')
        if sub_info_row:
            sub_info = sub_info_row.find('span', class_='subline')
            if sub_info:
                # 查找 age 元素
                age_span = sub_info.find('span', class_='age')
                if age_span:
                    age_link = age_span.find('a')
                    if age_link:
                        print(f"  Age link text: '{age_link.get_text()}'")
                        print(f"  Age link attrs: {age_link.attrs}")
                        
                        # 检查是否有 title 属性
                        title_attr = age_link.get('title')
                        if title_attr:
                            print(f"  Title attribute: '{title_attr}'")
                            # 尝试不同的正则表达式提取时间戳
                            # 方法1: 匹配末尾的数字
                            timestamp_match1 = re.search(r'(\d+)$', title_attr)
                            if timestamp_match1:
                                print(f"  Method 1 - Extracted timestamp: {timestamp_match1.group(1)}")
                            else:
                                print("  Method 1 - No timestamp found in title")
                                
                            # 方法2: 匹配中间的数字
                            timestamp_match2 = re.search(r'\s(\d{10,})\s', title_attr)
                            if timestamp_match2:
                                print(f"  Method 2 - Extracted timestamp: {timestamp_match2.group(1)}")
                            else:
                                print("  Method 2 - No timestamp found in title")
                                
                            # 方法3: 直接分割字符串
                            parts = title_attr.split()
                            for part in parts:
                                if part.isdigit() and len(part) >= 10:
                                    print(f"  Method 3 - Extracted timestamp: {part}")
                        else:
                            print("  No title attribute found")
                    else:
                        print("  No age link found")
                else:
                    print("  No age span found")
            else:
                print("  No subline found")
        else:
            print("  No sub info row found")

if __name__ == "__main__":
    debug_timestamp_extraction()