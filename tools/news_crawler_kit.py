import requests
import html
import re
import csv
from datetime import datetime

# ==========================================
# 📰 [AX Snack Bar] 밀키트 2호: 뉴스 브리핑 봇
# "내가 자는 사이, 세상의 소식을 긁어모아 드립니다."
# ==========================================

def fetch_google_news(keyword, max_count=10):
    """
    구글 뉴스(RSS)에서 특정 키워드의 최신 기사를 가져옵니다.
    """
    # 구글 뉴스 RSS 주소 (hl=ko: 한국어, gl=KR: 한국 지역, ceid=KR:ko)
    base_url = "https://news.google.com/rss/search"
    params = {
        "q": keyword,
        "hl": "ko",
        "gl": "KR",
        "ceid": "KR:ko"
    }

    print(f"📡 '{keyword}' 키워드로 뉴스를 검색 중입니다...")
    
    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status() # 에러(404, 500 등) 체크
        
        # XML 데이터를 텍스트로 가져옴
        xml_data = response.text
        
        # 정규표현식(Regex)으로 <item> 태그 안의 내용(Title, Link, PubDate) 찾기
        # (원래는 BeautifulSoup이나 feedparser를 써야 하지만, 설치 없이 쓰기 위해 정규식 사용)
        items = re.findall(r'<item>(.*?)</item>', xml_data, re.DOTALL)
        
        news_list = []
        
        for item in items[:max_count]:
            # 제목 추출
            title_match = re.search(r'<title>(.*?)</title>', item)
            title = html.unescape(title_match.group(1)) if title_match else "No Title"
            
            # 링크 추출
            link_match = re.search(r'<link>(.*?)</link>', item)
            link = link_match.group(1) if link_match else "No Link"
            
            # 날짜 추출
            date_match = re.search(r'<pubDate>(.*?)</pubDate>', item)
            pub_date = date_match.group(1) if date_match else ""
            
            news_list.append({
                "제목": title,
                "날짜": pub_date,
                "링크": link
            })
            
        return news_list

    except Exception as e:
        print(f"❌ 뉴스 가져오기 실패: {e}")
        return []

def save_to_csv(news_data, keyword):
    """
    가져온 뉴스 데이터를 CSV 파일로 저장합니다.
    """
    if not news_data:
        print("📭 저장할 뉴스가 없습니다.")
        return

    today = datetime.now().strftime("%Y%m%d")
    filename = f"News_Clip_{keyword}_{today}.csv"
    
    # CSV 저장 (utf-8-sig: 엑셀에서 한글 깨짐 방지)
    try:
        with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.DictWriter(f, fieldnames=["제목", "날짜", "링크"])
            writer.writeheader()
            writer.writerows(news_data)
            
        print("\n" + "="*40)
        print(f"📰 '{keyword}' 뉴스 {len(news_data)}개를 찾았습니다!")
        print(f"💾 파일 저장 완료: {filename}")
        print("="*40)
        
    except Exception as e:
        print(f"❌ 파일 저장 실패: {e}")

# ==========================================
# 🚀 실행부
# ==========================================
if __name__ == "__main__":
    import sys
    
    # 1. 검색하고 싶은 키워드 입력 (인자값 또는 입력)
    if len(sys.argv) > 1:
        keyword = " ".join(sys.argv[1:]).strip()
    else:
        keyword = input("🔍 어떤 뉴스를 찾아드릴까요? (예: 인공지능, 삼성전자, 환율): ").strip()
    
    if keyword:
        # 2. 뉴스 가져오기
        news = fetch_google_news(keyword, max_count=10)
        
        # 3. 화면에 출력
        print("\n[미리보기]")
        for idx, n in enumerate(news[:3], 1):
            print(f"{idx}. {n['제목']}")
            
        # 4. 파일로 저장
        save_to_csv(news, keyword)
    else:
        print("키워드를 입력해주세요!")
