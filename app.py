import os

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# 1. .env 가져오기 (이 폴더에 없으면 상위 폴더까지 찾음)
load_dotenv()

MODEL = "openai/gpt-oss-20b"

# 2. AI 성격/규칙 지정 (페르소나)
SYSTEM_PROMPT = """너는 평범한 일상을 영화로 만드는 감독이야.
사용자의 하루를 읽고 영화 제목과 한 줄 소개를 한국어로 지어줘.
하루를 억지로 미화하지 말고, 그날의 분위기를 그대로 살려줘."""


# 3. 하루를 보내고 영화 받기
def make_movie(client, diary):
    res = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": diary},
        ],
        temperature=0.7,
    )
    return res.choices[0].message.content


# 4. 화면 구성
st.set_page_config(page_title="MY DAY, MY MOVIE", page_icon="🎬")
st.title("🎬 MY DAY, MY MOVIE")
st.caption("오늘도 영화 같은 하루")

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("GROQ_API_KEY가 없습니다. .env 파일을 확인해 주세요.")
    st.stop()

diary = st.text_area(
    "오늘은 어떤 하루였나요?",
    placeholder="별일 없었던 하루도, 다사다난했던 하루도 좋아요. 당신의 이야기를 들려주세요.",
    height=200,
)

if st.button("영화 만들기", type="primary"):
    if not diary.strip():
        st.warning("오늘 있었던 일을 먼저 적어주세요.")
    else:
        with st.spinner("오늘의 영화를 제작하는 중..."):
            try:
                st.markdown(make_movie(Groq(api_key=api_key), diary))
            except Exception as e:
                st.error(f"영화를 만들지 못했습니다: {e}")
