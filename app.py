# app.py
import streamlit as st
from agent import app as agent_app  # agent.py에서 만든 그래프 가져오기

st.set_page_config(page_title="AI Financial Analyst", layout="wide")

st.title("AI Financial Analyst Agent")
st.caption("Powered by LangGraph & Local vLLM (Qwen2.5)")

# 사이드바: 설정 및 설명
with st.sidebar:
    st.header("About")
    st.markdown("""
    이 에이전트는 **LangGraph**로 설계되었으며,
    **vLLM**을 통해 로컬(Colab)에서 추론합니다.
    
    1. 실시간 주가 조회 (yfinance)
    2. 최신 뉴스 검색 (Tavily)
    3. 투자 리포트 작성 (LLM)
    """)

# 메인 화면: 입력 및 결과
ticker = st.text_input("분석할 주식 티커를 입력하세요 (예: NVDA, AAPL, TSLA)", "NVDA")

if st.button("분석 시작 "):
    with st.spinner(f"{ticker} 데이터를 수집하고 분석 중입니다..."):
        try:
            # 에이전트 실행
            initial_state = {"ticker": ticker}
            result = agent_app.invoke(initial_state)
            
            # 결과 화면 구성 (2단 컬럼)
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.subheader("📊 Market Data")
                price_info = result['price_info']
                st.metric(
                    label="Current Price", 
                    value=f"${price_info.get('current_price', 0)}",
                    delta=f"{price_info.get('change_pct', 0)}%"
                )
                
                st.subheader("📰 Recent News")
                for news in result['news_list']:
                    st.markdown(f"- [{news['title']}]({news['url']})")

            with col2:
                st.subheader("🧠 AI Analysis Report")
                st.info(result['final_report'])
                
        except Exception as e:
            st.error(f"에러가 발생했습니다: {e}")
