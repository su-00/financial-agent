import os
from pyngrok import ngrok


# 2. ngrok 연결
NGROK_AUTH_TOKEN = ""
ngrok.set_auth_token(NGROK_AUTH_TOKEN)
public_url = ngrok.connect(8000).public_url
print(f"\n ngrok 주소: {public_url}/v1")

# 3. vLLM 실행 
!python -m vllm.entrypoints.openai.api_server \
    --model Qwen/Qwen2.5-1.5B-Instruct \
    --dtype=float16 \
    --max-model-len 1024 \
    --gpu-memory-utilization 0.7 \
    --enforce-eager \
    --port 8000
