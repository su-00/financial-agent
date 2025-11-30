vLLM과 LangGraph를 활용한 실시간 주식 분석 에이전트


## Features
- **Real-time Data**: `yfinance`와 `Tavily Search`를 통한 실시간 주가/뉴스 반영
- **Local LLM Serving**: `vLLM`을 활용하여 T4 GPU(Colab) 환경에서 `Qwen2.5-1.5B` 최적화 서빙
- **Agent Workflow**: `LangGraph` 기반의 [검색 -> 분석 -> 리포트] 추론 루프 설계

## Tech Stack
- **Serving**: vLLM, ngrok, Google Colab
- **Agent**: LangGraph, LangChain
- **Frontend**: Streamlit

## Demo


https://github.com/user-attachments/assets/9cb3c388-9438-4ac8-83a6-db4d4601f8ab



