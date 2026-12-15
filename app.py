import streamlit as st
from dotenv import load_dotenv

from ai import AllModelsBusy, make_clients
from export import show_export
from movie import AUTO, GENRES, MAX_DIARY, SAFE_GENRE, analyze_diary, make_extras, make_movie
from view import show_brand, show_extras, show_help, show_movie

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


def add_extras(clients, today):
    """부가 콘텐츠는 버튼을 눌렀을 때만 만들어 토큰을 아낀다."""
    now = today["movies"][today["genre"]]
    extras, info = make_extras(clients, today["diary"], now["movie"])
    now["extras"] = extras
    today["tokens"] += info["tokens"]


def run(message, work, *args):
    """AI 작업을 실행하고, 모든 모델이 막혔으면 안내를 보여준다."""
    with st.spinner(message):
        try:
            work(*args)
            return True
        except AllModelsBusy as e:
            print(e)
            st.error("지금은 상영관이 모두 만석이에요. 1분쯤 뒤에 다시 시도해 주세요. "
                     "계속 안 된다면 오늘의 무료 사용량을 다 쓴 것일 수 있어요.")
            return False


# 3. 입력 화면
st.set_page_config(page_title="MY DAY, MY MOVIE", page_icon="🎬")
show_brand()

clients = make_clients()
if not clients:
    st.error("API 키가 없습니다. .env 파일에 GROQ_API_KEY를 넣어주세요.")
    st.stop()

diary = st.text_area(
    "오늘은 어떤 하루였나요?",
    placeholder="별일 없었던 하루도, 다사다난했던 하루도 좋아요. 당신의 이야기를 들려주세요.",
    height=180,
    max_chars=MAX_DIARY,
)
choice = st.selectbox("장르", [AUTO, *GENRES])

if st.button("🎬 영화 만들기", type="primary", use_container_width=True):
    if not diary.strip():
        st.warning("오늘 있었던 일을 먼저 적어주세요.")
    else:
        run("오늘의 영화를 제작하는 중...", open_movie, clients, diary.strip(), choice)

# 4. 결과 화면
today = st.session_state.get("today")
if today and today["analysis"]["level"] == "crisis":
    show_help()
elif today and "genre" in today:
    now = today["movies"][today["genre"]]
    normal = today["analysis"]["level"] == "normal"
    show_movie(now["movie"], today["choice"], today["analysis"])

    # 5. 부가 콘텐츠 (무거운 하루에는 만들지 않음)
    if "extras" in now:
        show_extras(now["extras"])
    elif normal:
        st.write("")
        if st.button("🍿 쿠키 영상까지 보기 (평점 · 관객 리뷰 · 엔딩 크레딧)", use_container_width=True):
            if run("관객 반응을 모으는 중...", add_extras, clients, today):
                st.rerun()

    st.divider()
    show_export(now["movie"], now.get("extras"))

    # 6. 같은 하루를 다른 장르로 다시 보기
    if normal:
        st.subheader("🎟️ 같은 하루, 다른 장르로 다시 보기")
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
            if clicked and run("다른 장르로 다시 찍는 중...", open_movie, clients, today["diary"], name):
                st.rerun()

    st.caption(f"제작 모델: {now['info']['model']} · 이 하루에 사용한 토큰: {today['tokens']:,}")
