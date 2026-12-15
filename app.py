import os

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

from movie import AUTO, GENRES, make_movie

# 1. .env 가져오기 (이 폴더에 없으면 상위 폴더까지 찾음)
load_dotenv()


# 2. 완성된 영화 보여주기
def show_movie(movie, chosen_genre):
    picked_by_ai = chosen_genre == AUTO
    changed = not picked_by_ai and movie["genre"] != chosen_genre

    with st.container(border=True):
        if changed:
            st.caption(f"오늘의 이야기는 {chosen_genre} 대신 차분한 {movie['genre']}로 담았어요")
        else:
            st.caption("AI가 선정한 오늘의 장르" if picked_by_ai else "내가 고른 오늘의 장르")
        # 장르는 한눈에 보이도록 크게 (장르 이름은 정해진 목록에서만 나옴)
        st.markdown(
            f"""<div style="display:inline-block; padding:0.3rem 1.4rem; margin-bottom:0.5rem;
            border-radius:0.6rem; background:#E50914; color:white;
            font-size:2.4rem; font-weight:800;">{GENRES[movie['genre']]['emoji']} {movie['genre']}</div>""",
            unsafe_allow_html=True,
        )
        st.header(f"《{movie['title']}》")
        st.markdown(f"*{movie['poster_copy']}*")
        st.markdown(movie["logline"])
        if picked_by_ai:
            st.caption(f"선정 이유: {movie['genre_reason']}")

        st.subheader("🎞️ SYNOPSIS")
        st.markdown(movie["synopsis"])

        st.subheader("🎭 CAST")
        st.markdown("\n".join(f"- **{c['role']}**: {c['name']}" for c in movie["cast"]))

        st.subheader("💬 오늘의 명대사")
        st.markdown(f"> \"{movie['quote']}\"")

        if "critic_review" in movie:  # 무거운 하루에는 평가를 붙이지 않음
            st.subheader("📰 평론가 한줄평")
            st.markdown(movie["critic_review"])

        st.subheader("🎬 감독의 한마디")
        st.markdown(movie["director_comment"])


# 3. 화면 구성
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
genre = st.selectbox("장르", [AUTO, *GENRES])

# 4. 영화 만들기 (화면이 다시 그려져도 남도록 session_state에 저장)
if st.button("영화 만들기", type="primary"):
    if not diary.strip():
        st.warning("오늘 있었던 일을 먼저 적어주세요.")
    else:
        with st.spinner("오늘의 영화를 제작하는 중..."):
            try:
                st.session_state.movie = make_movie(Groq(api_key=api_key), diary, genre)
                st.session_state.chosen_genre = genre
            except Exception as e:
                st.error(f"영화를 만들지 못했습니다. 잠시 후 다시 시도해 주세요. ({e})")

if "movie" in st.session_state:
    show_movie(st.session_state.movie, st.session_state.chosen_genre)
