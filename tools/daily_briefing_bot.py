import requests
import re
import html
from datetime import datetime
import random
import os

# ==========================================
# 📰 [FreeFlow] Daily Briefing Bot (Prototype)
# "뉴스를 읽고, 요약하고, 예쁜 레터로 구워냅니다."
# ==========================================

class BriefingBot:
    def __init__(self, agent_name="Creative Muse"):
        self.agent_name = agent_name
        self.today = datetime.now().strftime("%Y-%m-%d")

    def fetch_news(self, keyword, max_count=5):
        """구글 뉴스 RSS에서 최신 기사를 가져옵니다."""
        print(f"📡 '{keyword}' 관련 최신 뉴스를 수집하는 중...")
        
        base_url = "https://news.google.com/rss/search"
        params = {"q": keyword, "hl": "ko", "gl": "KR", "ceid": "KR:ko"}
        
        try:
            response = requests.get(base_url, params=params, timeout=10)
            xml_data = response.text
            items = re.findall(r'<item>(.*?)</item>', xml_data, re.DOTALL)
            
            news_list = []
            for item in items[:max_count]:
                title_match = re.search(r'<title>(.*?)</title>', item)
                link_match = re.search(r'<link>(.*?)</link>', item)
                
                if title_match and link_match:
                    news_list.append({
                        "title": html.unescape(title_match.group(1)),
                        "link": link_match.group(1),
                        "summary": "" # 나중에 채워질 부분
                    })
            return news_list
        except Exception as e:
            print(f"❌ 뉴스 수집 실패: {e}")
            return []

    def mock_ai_summary(self, news_items):
        """
        (Mock) 거대언어모델(LLM)이 요약한 것처럼 시늉을 냅니다.
        실제 API 연결 전, 프로세스 테스트용입니다.
        """
        print("🧠 'Creative Muse'가 기사를 읽고 인사이트를 도출하는 중... (Mocking)")
        
        # 'Muse' 페르소나의 코멘트 리스트
        comments = [
            "이건 꽤 흥미로운 변화네요. 우리도 주목해야겠습니다.",
            "전형적인 트렌드 키워드입니다. 실무 적용점은 고민이 필요해 보여요.",
            "드디어 이 기술이 여기까지 왔군요. 자동화 도입이 시급합니다.",
            "경쟁사들도 다들 이쪽을 보고 있네요. 놓치면 안 되겠습니다.",
            "핵심은 '효율성'입니다. 이 기사가 바로 그 증거죠."
        ]
        
        for news in news_items:
            # 제목을 기반으로 그럴싸한 가짜 요약 생성
            fake_summary = f"Key Insight: {news['title']}에 대한 심층 분석 결과, 시장의 흐름이 변화하고 있음을 시사합니다."
            muse_comment = f" muse's Note: {random.choice(comments)}"
            news['summary'] = f"{fake_summary}<br><br><span style='color:#FF8C42; font-weight:bold;'>{muse_comment}</span>"
            
        return news_items

    def generate_html_letter(self, keyword, news_items):
        """수집된 뉴스를 예쁜 HTML 뉴스레터로 만듭니다."""
        print("🎨 뉴스레터 디자인 렌더링 중...")
        
        html_content = f"""
        <!DOCTYPE html>
        <html lang="ko">
        <head>
            <meta charset="UTF-8">
            <style>
                body {{ font-family: 'Pretendard', sans-serif; background-color: #F7FAFC; color: #2D3748; padding: 40px; }}
                .container {{ max-width: 700px; margin: 0 auto; background: white; padding: 40px; border-radius: 20px; box-shadow: 0 10px 25px rgba(0,0,0,0.05); }}
                .header {{ text-align: center; border-bottom: 2px solid #FF8C42; padding-bottom: 20px; margin-bottom: 30px; }}
                .header h1 {{ margin: 0; color: #2D3748; font-size: 28px; }}
                .header p {{ color: #718096; margin-top: 10px; }}
                .news-item {{ margin-bottom: 30px; padding-bottom: 20px; border-bottom: 1px solid #E2E8F0; }}
                .news-title {{ font-size: 18px; font-weight: bold; color: #2D3748; text-decoration: none; display: block; margin-bottom: 10px; }}
                .news-title:hover {{ color: #FF8C42; }}
                .news-summary {{ background: #FAFAFA; padding: 15px; border-radius: 10px; font-size: 14px; line-height: 1.6; color: #4A5568; border-left: 4px solid #CBD5E0; }}
                .footer {{ text-align: center; margin-top: 40px; font-size: 12px; color: #A0AEC0; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>Daily FreeFlow Briefing</h1>
                    <p>Keyword: <strong>{keyword}</strong> | Date: {self.today}</p>
                </div>
        """
        
        for news in news_items:
            html_content += f"""
                <div class="news-item">
                    <a href="{news['link']}" target="_blank" class="news-title">{news['title']}</a>
                    <div class="news-summary">{news['summary']}</div>
                </div>
            """
            
        # 📢 [Marketing] Add CTA Banner
        html_content += f"""
            <div style="margin-top:40px; padding:30px; background:#2D3748; border-radius:15px; text-align:center; color:white;">
                <h3 style="margin-top:0; color:#FF8C42;">이 뉴스를 매일 자동으로 받고 싶다면?</h3>
                <p style="color:#CBD5E0; font-size:14px;">파이썬 설치 없이, 3시간 만에<br>나만의 뉴스 봇을 만드는 법을 알려드립니다.</p>
                <a href="https://foolpoet44.github.io/my_avengers/" target="_blank" 
                   style="display:inline-block; margin-top:15px; padding:10px 20px; background:#FF8C42; color:white; text-decoration:none; border-radius:20px; font-weight:bold;">
                   🚀 AX 스낵바 구경하기
                </a>
            </div>
        """

        html_content += f"""
                <div class="footer">
                    Edited by AI Agent '{self.agent_name}'<br>
                    © 2026 FreeFlow. All rights reserved.
                </div>
            </div>
        </body>
        </html>
        """
        
        filename = f"Daily_Briefing_{keyword}_{self.today}.html"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
            
        return filename

# ==========================================
# 🚀 실행 (Main)
# ==========================================
if __name__ == "__main__":
    bot = BriefingBot()
    
    # 1. 키워드 설정
    target_keyword = "HR 기술 트렌드" # 테스트용 고정 키워드
    
    # 2. 실행 프로세스
    news = bot.fetch_news(target_keyword)
    if news:
        news_summarized = bot.mock_ai_summary(news)
        output_file = bot.generate_html_letter(target_keyword, news_summarized)
        
        print("\n" + "="*40)
        print(f"✅ 뉴스레터 발행 완료!")
        print(f"📩 파일 위치: {os.path.abspath(output_file)}")
        print("="*40)
    else:
        print("뉴스를 찾지 못했습니다.")
