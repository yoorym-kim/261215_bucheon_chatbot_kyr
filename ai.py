"""AI 호출 담당. 한도를 다 쓰면 다음 모델로 자동 전환한다."""
import json
import os
import re

from groq import Groq
from openai import OpenAI

QWEN = {"provider": "groq", "model": "qwen/qwen3.8-27b", "effort": "none"}
GPT_120B = {"provider": "groq", "model": "openai/gpt-oss-120b", "effort": "low"}
GPT_20B = {"provider": "groq", "model": "openai/gpt-oss-20b", "effort": "low"}
GEMINI = {"provider": "gemini", "model": "gemini-flash-lite-latest", "effort": "low"}

# Groq 무료 한도는 모델마다 따로 계산되므로, 앞 모델이 막히면 뒤 모델을 쓴다.
# 분석은 가벼운 모델부터, 영화 제작은 예고편 말투가 좋은 모델부터 쓴다.
ANALYZE_MODELS = [GPT_20B, QWEN, GPT_120B, GEMINI]
MOVIE_MODELS = [QWEN, GEMINI, GPT_120B, GPT_20B]
EXTRAS_MODELS = [GEMINI, QWEN, GPT_120B, GPT_20B]

# 한국어 답변에 가끔 섞이는 한자와 일본어
FOREIGN = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")


class AllModelsBusy(Exception):
    """쓸 수 있는 모델이 모두 막혔을 때"""


def make_clients():
    """키가 있는 서비스만 준비한다. 막히면 기다리지 않고 바로 다음 모델로 넘어간다."""
    clients = {}
    if os.getenv("GROQ_API_KEY"):
        clients["groq"] = Groq(api_key=os.getenv("GROQ_API_KEY"), max_retries=0, timeout=30)
    if os.getenv("GEMINI_API_KEY"):
        clients["gemini"] = OpenAI(
            api_key=os.getenv("GEMINI_API_KEY"),
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
            max_retries=0,
            timeout=30,
        )
    return clients


def ask_json(clients, models, system, user, schema, temperature, max_tokens):
    """모델을 순서대로 시도해 (답변 딕셔너리, 사용 정보)를 돌려준다."""
    errors = []
    for m in models:
        if m["provider"] not in clients:
            continue
        # gpt-oss와 gemini는 생각하는 데도 토큰을 쓰므로 여유를 더 준다
        limit = max_tokens if m["effort"] == "none" else max_tokens + 800
        try:
            res = clients[m["provider"]].chat.completions.create(
                model=m["model"],
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                temperature=temperature,
                max_completion_tokens=limit,
                reasoning_effort=m["effort"],
                response_format={
                    "type": "json_schema",
                    "json_schema": {"name": "answer", "strict": True, "schema": schema},
                },
            )
            answer = res.choices[0].message.content
            # 일기에 원래 한자나 일본어가 있었다면 그대로 허용
            if FOREIGN.search(answer) and not FOREIGN.search(user):
                raise ValueError("한자나 일본어가 섞인 답변")
            data = json.loads(answer)
            return data, {"model": m["model"], "tokens": res.usage.total_tokens}
        except Exception as e:  # 한도 초과, 서버 오류, 잘리거나 이상한 답변은 다음 모델로
            errors.append(f"{m['model']}: {e}")
            print(f"[모델 전환] {m['model']} 실패 - {type(e).__name__}")
    raise AllModelsBusy("\n".join(errors))
