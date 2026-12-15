import streamlit as st
from dotenv import load_dotenv

from ai import AllModelsBusy, make_clients
from export import show_export
from movie import AUTO, GENRES, MAX_DIARY, SAFE_GENRE, analyze_diary, make_movie

# 1. .env 가져오기 (이 폴더에 없으면 상위 폴더까지 찾음)
load_dotenv()


# 2. 영화 만들기 (이미 만든 장르는 저장해 둔 것을 다시 보여줘서 토큰을 아낌)
def open_movie(clients, diary, choice):
    today = st.session_state.get("today")

    # 새로운 일기일 때만 분석하고, 같은 일기면 분석 결과를 재사용
    if not today or today["diary"] != diary:
        analysis, info = analyze_diary(clients, diary)
        today = {"diary": diary, "analysis": analysis, "movies": {}, "tokens": info["tokens"]}
        st.session_state.today = today

    level = today["analysis"]["level"]
    if level == "crisis":
        return
    if level == "heavy":
        genre = SAFE_GENRE
    else:
        genre = today["analysis"]["genre"] if choice == AUTO else choice

    if genre not in today["movies"]:
        movie, info = make_movie(clients, diary, genre, heavy=level == "heavy")
        today["movies"][genre] = {"movie": movie, "info": info}
        today["tokens"] += info["tokens"]
    today["genre"], today["choice"] = genre, choice


def try_open_movie(clients, diary, choice):
    with st.spinner("오늘의 영화를 제작하는 중..."):
        try:
            open_movie(clients, diary, choice)
            return True
        except AllModelsBusy as e:
            print(e)
            st.error("지금은 상영관이 모두 만석이에요. 1분쯤 뒤에 다시 시도해 주세요. "
                     "계속 안 된다면 오늘의 무료 사용량을 다 쓴 것일 수 있어요.")
            return False


# 3. 완성된 영화 보여주기
def show_movie(movie, choice, analysis):
    with st.container(border=True):
        if choice not in (AUTO, movie["genre"]):
            st.caption(f"오늘의 이야기는 {choice} 대신 차분한 {movie['genre']}로 담았어요")
        else:
            st.caption("AI가 선정한 오늘의 장르" if choice == AUTO else "내가 고른 오늘의 장르")
        # 장르 이름은 정해진 목록에서만 나오므로 HTML로 꾸며도 안전함
        st.markdown(
            f"""<span style="padding:0.25rem 0.8rem; border-radius:0.4rem; background:#E50914;
            color:white; font-size:1.1rem; font-weight:700;">{GENRES[movie['genre']]['emoji']} {movie['genre']}</span>""",
            unsafe_allow_html=True,
        )
        st.header(f"《{movie['title']}》")
        st.markdown(f"*{movie['poster_copy']}*")
        st.markdown(movie["logline"])
        if choice == AUTO and analysis["level"] == "normal":
            st.caption(f"선정 이유: {analysis['reason']}")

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


# 4. 힘든 마음이 담긴 일기에는 영화 대신 도움받을 곳을 안내
def show_help():
    with st.container(border=True):
        st.subheader("오늘은 영화보다 당신이 먼저예요")
        st.markdown(
            "많이 힘든 하루였던 것 같아요. 혼자 견디지 않아도 괜찮아요.\n\n"
            "- **자살예방 상담전화 109** (24시간, 무료)\n"
            "- 지금 위험한 상황이라면 **119** 또는 **112**\n\n"
            "가까운 사람에게 지금 마음을 한마디만 전해보는 것도 좋아요."
        )


# 5. 화면 구성
st.set_page_config(page_title="MY DAY, MY MOVIE", page_icon="🎬")
st.title("🎬 MY DAY, MY MOVIE")
st.caption("오늘도 영화 같은 하루")

clients = make_clients()
if not clients:
    st.error("API 키가 없습니다. .env 파일에 GROQ_API_KEY를 넣어주세요.")
    st.stop()

diary = st.text_area(
    "오늘은 어떤 하루였나요?",
    placeholder="별일 없었던 하루도, 다사다난했던 하루도 좋아요. 당신의 이야기를 들려주세요.",
    height=200,
    max_chars=MAX_DIARY,
)
choice = st.selectbox("장르", [AUTO, *GENRES])

if st.button("영화 만들기", type="primary"):
    if not diary.strip():
        st.warning("오늘 있었던 일을 먼저 적어주세요.")
    else:
        try_open_movie(clients, diary.strip(), choice)

today = st.session_state.get("today")
if today and today["analysis"]["level"] == "crisis":
    show_help()
elif today and "genre" in today:
    now = today["movies"][today["genre"]]
    show_movie(now["movie"], today["choice"], today["analysis"])
    show_export(now["movie"])

    # 6. 같은 하루를 다른 장르로 다시 보기
    if today["analysis"]["level"] == "normal":
        st.subheader("🍿 같은 하루, 다른 장르로 다시 보기")
        st.caption("✓ 표시는 이미 만든 영화예요. 바로 다시 볼 수 있어요.")
        cols = st.columns(5)
        for i, (name, g) in enumerate(GENRES.items()):
            done = " ✓" if name in today["movies"] else ""
            clicked = cols[i % 5].button(
                f"{g['emoji']} {name}{done}",
                key=f"again_{name}",
                disabled=name == today["genre"],
                use_container_width=True,
            )
            if clicked and try_open_movie(clients, today["diary"], name):
                st.rerun()

    st.caption(f"제작 모델: {now['info']['model']} · 이 하루에 사용한 토큰: {today['tokens']:,}")
