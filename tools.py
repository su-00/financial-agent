import yfinance as yf
from tavily import TavilyClient
import os
from dotenv import load_dotenv
from datetime import datetime

# 환경변수 로드
load_dotenv()

# 1. 주식 가격 조회 도구
def get_stock_price(ticker: str):
    """
    특정 주식(ticker)의 현재 가격과 전일 대비 변동률을 조회합니다.
    예: ticker='NVDA'
    """
    try:
        stock = yf.Ticker(ticker)
        # 최근 5일치 데이터 가져오기
        hist = stock.history(period="5d")
        
        if hist.empty:
            return {"error": "데이터를 찾을 수 없습니다."}
            
        current_price = hist['Close'].iloc[-1]
        prev_price = hist['Close'].iloc[-2]
        change_pct = ((current_price - prev_price) / prev_price) * 100
        
        return {
            "ticker": ticker,
            "current_price": round(current_price, 2),
            "change_pct": round(change_pct, 2),
            "date": datetime.now().strftime("%Y-%m-%d")
        }
    except Exception as e:
        return {"error": str(e)}

# 2. 금융 뉴스 검색 도구
def get_financial_news(query: str):
    """
    특정 키워드(query)에 대한 최신 금융 뉴스를 검색합니다.
    """
    tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    
    # 금융 관련 컨텍스트를 추가하여 검색 품질 향상
    search_query = f"{query} stock news financial analysis"
    
    response = tavily.search(
        query=search_query,
        search_depth="basic",
        max_results=3,
        include_answer=False,
        include_raw_content=False
    )
    
    news_list = []
    for result in response.get('results', []):
        news_list.append({
            "title": result['title'],
            "url": result['url'],
            "content": result['content']
        })
        
    return news_list

# --- 테스트 코드 (이 파일을 직접 실행할 때만 작동) ---
if __name__ == "__main__":
    print(">>> NVDA 주가 조회 테스트:")
    print(get_stock_price("NVDA"))
    
    print("\n>>> NVDA 뉴스 검색 테스트:")
    news = get_financial_news("NVIDIA financial performance")
    for n in news:
        print(f"- {n['title']}")
