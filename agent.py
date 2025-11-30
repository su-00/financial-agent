import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from typing import TypedDict, List
from tools import get_stock_price, get_financial_news  

load_dotenv()

# 1. LLM 설정 (Colab vLLM 연결)
llm = ChatOpenAI(
    base_url=os.getenv("OPENAI_API_BASE"),
    api_key="EMPTY", 
    model="Qwen/Qwen2.5-1.5B-Instruct",
    temperature=0,
    default_headers={"ngrok-skip-browser-warning": "true"}
)

# 2. 상태(State) 정의: 에이전트가 기억할 메모리
class AgentState(TypedDict):
    ticker: str          # 사용자가 요청한 주식 (예: NVDA)
    price_info: dict     # 수집된 가격 정보
    news_list: List[dict]# 수집된 뉴스 목록
    final_report: str    # 최종 분석 리포트

# 3. 노드(Node) 정의: 각 단계별 작업
def search_node(state: AgentState):
    """가격과 뉴스를 수집하는 단계"""
    ticker = state['ticker']
    print(f"🔍 [Search] {ticker} 정보 수집 중...")
    
    # tools.py 함수 사용
    price = get_stock_price(ticker)
    news = get_financial_news(ticker)
    
    return {"price_info": price, "news_list": news}

def analyze_node(state: AgentState):
    """수집된 정보를 바탕으로 LLM이 분석하는 단계"""
    print(f"[Analyze] {state['ticker']} 분석 리포트 작성 중...")
    
    price = state['price_info']
    news_text = "\n".join([f"- {n['title']}" for n in state['news_list']])
    
    # 프롬프트 작성
    prompt = f"""
    You are a professional financial analyst.
    
    Target Stock: {state['ticker']}
    Current Price: ${price.get('current_price', 'N/A')}
    
    Recent News:
    {news_text}
    
    Based on the news and price, write a brief investment analysis report (3-5 sentences).
    Focus on the sentiment (Bullish/Bearish) and key reasons.
    """
    
    # LLM 호출
    response = llm.invoke(prompt)
    
    return {"final_report": response.content}

# 4. 그래프(Graph) 조립
workflow = StateGraph(AgentState)

# 노드 추가
workflow.add_node("search", search_node)
workflow.add_node("analyze", analyze_node)

# 엣지(흐름) 연결: 시작 -> 검색 -> 분석 -> 끝
workflow.set_entry_point("search")
workflow.add_edge("search", "analyze")
workflow.add_edge("analyze", END)

app = workflow.compile()

