"""화면에 보여주는 부분 (포스터, 본문, 부가 콘텐츠, 안내)"""
from html import escape

import streamlit as st

from movie import AUTO, GENRES

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Nanum+Myeongjo:wght@400;700&display=swap');

.block-container { max-width: 760px; padding-top: 3.5rem; }

.brand { text-align: center; margin-bottom: 1.5rem; }
.brand-name { font-family: 'Black Han Sans', sans-serif; font-size: 2.6rem; letter-spacing: 0.04em; line-height: 1.2; }
.brand-copy { color: #E9B44C; font-size: 1.15rem; font-weight: 700; margin-top: 0.5rem; word-break: keep-all; }
.brand-story { color: #B9B4AA; font-size: 0.95rem; line-height: 1.8; margin-top: 0.8rem; word-break: keep-all; }

.poster { text-align: center; padding: 2.4rem 1.6rem 2rem; border-radius: 0.8rem; border: 1px solid #33333F; margin-bottom: 1.2rem; }
.poster-note { color: #D8D3C8; font-size: 0.85rem; margin-bottom: 0.7rem; }
.poster-genre { display: inline-block; padding: 0.2rem 0.8rem; border-radius: 99px;
    background: rgba(0, 0, 0, 0.35); border: 1px solid rgba(255, 255, 255, 0.35); font-size: 0.95rem; font-weight: 700; }
.poster-title { font-family: 'Black Han Sans', sans-serif; font-size: 2.7rem; line-height: 1.25;
    margin: 1.1rem 0 0.7rem; word-break: keep-all; }
.poster-copy { font-size: 1.1rem; font-weight: 600; word-break: keep-all; }
.poster-logline { color: #D8D3C8; margin-top: 0.9rem; word-break: keep-all; }

.label { color: #E9B44C; font-size: 0.85rem; font-weight: 700; letter-spacing: 0.08em; margin: 2.2rem 0 0.6rem; }
.body { line-height: 1.8; word-break: keep-all; }
.quote { font-size: 1.25rem; font-weight: 700; line-height: 1.6; word-break: keep-all; }
.row { display: flex; gap: 1rem; padding: 0.3rem 0; line-height: 1.6; }
.row-role { flex: 0 0 6rem; color: #B9B4AA; }

/* 부가 콘텐츠: 본편과 구분되도록 패널에 담고 제목 색을 다르게 */
.extras { margin-top: 2.8rem; padding: 1.8rem 1.6rem 1.6rem; border-radius: 0.8rem;
    background: #171B24; border: 1px solid #34506B; }
.extras-title { text-align: center; color: #8FD3E8; font-size: 1.15rem; font-weight: 800; }
.extras .label { color: #8FD3E8; }

/* 엔딩 크레딧: 검은 화면에 명조체, 직함은 오른쪽 정렬 / 이름은 왼쪽 정렬 */
.credits { background: #000; border-radius: 0.5rem; padding: 2.4rem 1rem; margin-top: 2.4rem;
    font-family: 'Nanum Myeongjo', serif; color: #F2EFE9; }
.credits-head { text-align: center; font-size: 0.85rem; letter-spacing: 0.35em; color: #B9B4AA; margin-bottom: 1.6rem; }
.credits-row { display: flex; gap: 1.6rem; line-height: 2.1; }
.credits-row div { flex: 1; word-break: keep-all; }
.credits-role { text-align: right; color: #B9B4AA; }
.credits-name { font-weight: 700; }
.credits-end { text-align: center; font-size: 1.3rem; letter-spacing: 0.3em; margin-top: 2rem; }
.stars { color: #E9B44C; letter-spacing: 0.1em; }
.score { font-size: 1.7rem; font-weight: 800; }
</style>
"""

# 장르별 포스터 색
COLORS = {
    "로맨스": "#8E2F4F", "코미디": "#A8571B", "시트콤": "#1F6F78", "청춘·성장": "#2F6B3F",
    "드라마": "#3C4A63", "스릴러": "#5A1420", "블랙코미디": "#3A3A40", "판타지": "#4B2E83",
    "공포": "#1E2A26", "다큐멘터리": "#5B4A32",
}


def html(text):
    st.markdown(text, unsafe_allow_html=True)


def section_html(label, body, css_class="body"):
    """AI가 쓴 글은 escape로 감싸 HTML로 실행되지 않게 한다."""
    return f'<div class="label">{label}</div><div class="{css_class}">{escape(body)}</div>'


def section(label, body, css_class="body"):
    html(section_html(label, body, css_class))


def show_brand():
    html(CSS + '<div class="brand"><div class="brand-name">MY DAY, MY MOVIE</div>'
               '<div class="brand-copy">때로는 인생이 영화보다 더 영화 같다</div>'
               '<div class="brand-story">이런 말, 들어보셨나요?<br>'
               '배꼽 빠지게 웃긴 일도, 이불을 걷어차고 싶은 일도, 별일 없이 지나간 일도<br>'
               '모두 당신이 주인공인 영화의 한 장면이에요. 오늘은 어떤 장면을 찍으셨나요?</div></div>')


def show_movie(movie, choice, analysis):
    genre = movie["genre"]
    if choice not in (AUTO, genre):
        note = f"오늘의 이야기는 {choice} 대신 차분한 {genre}로 담았어요"
    else:
        note = "AI가 선정한 오늘의 장르" if choice == AUTO else "내가 고른 오늘의 장르"
    html(
        f'<div class="poster" style="background: linear-gradient(170deg, {COLORS[genre]}, #14141A 92%);">'
        f'<div class="poster-note">{note}</div>'
        f'<div class="poster-genre">{GENRES[genre]["emoji"]} {genre}</div>'
        f'<div class="poster-title">《{escape(movie["title"])}》</div>'
        f'<div class="poster-copy">{escape(movie["poster_copy"])}</div>'
        f'<div class="poster-logline">{escape(movie["logline"])}</div></div>'
    )
    if choice == AUTO and analysis["level"] == "normal":
        st.caption(f"선정 이유: {analysis['reason']}")

    section("🎞️ SYNOPSIS", movie["synopsis"])
    rows = "".join(
        f'<div class="row"><div class="row-role">{escape(c["role"])}</div><div>{escape(c["name"])}</div></div>'
        for c in movie["cast"]
    )
    html(f'<div class="label">🎭 CAST</div>{rows}')
    section("💬 오늘의 명대사", f"“{movie['quote']}”", "quote")
    if "critic_review" in movie:  # 무거운 하루에는 평가를 붙이지 않음
        section("📰 평론가 한줄평", movie["critic_review"])
    section("🎬 감독의 한마디", movie["director_comment"])


def stars(score):
    full = round(score)
    return "★" * full + "☆" * (5 - full)


def show_extras(extras):
    reviews = "".join(
        f'<div class="body"><span class="stars">{stars(r["stars"])}</span> {escape(r["text"])}</div>'
        for r in extras["reviews"]
    )
    credits = "".join(
        f'<div class="credits-row"><div class="credits-role">{escape(c["role"])}</div>'
        f'<div class="credits-name">{escape(c["name"])}</div></div>'
        for c in extras["credits"]
    )
    html(
        '<div class="extras"><div class="extras-title">🍿 영화가 끝난 뒤</div>'
        '<div class="label">⭐ 오늘의 평점</div>'
        f'<div><span class="score">{extras["rating"]:.1f}</span> / 5.0 '
        f'<span class="stars">{stars(extras["rating"])}</span></div>'
        f'<div class="body">{escape(extras["rating_comment"])}</div>'
        f'<div class="label">👥 관객 리뷰</div>{reviews}'
        + section_html("🎞️ 쿠키 영상", extras["cookie"])
        + f'<div class="credits"><div class="credits-head">ENDING CREDITS</div>{credits}'
        '<div class="credits-end">THE END</div></div></div>'
    )


def show_help():
    """힘든 마음이 담긴 일기에는 영화 대신 도움받을 곳을 안내한다."""
    with st.container(border=True):
        st.subheader("오늘은 영화보다 당신이 먼저예요")
        st.markdown(
            "많이 힘든 하루였던 것 같아요. 혼자 견디지 않아도 괜찮아요.\n\n"
            "- **자살예방 상담전화 109** (24시간, 무료)\n"
            "- 지금 위험한 상황이라면 **119** 또는 **112**\n\n"
            "가까운 사람에게 지금 마음을 한마디만 전해보는 것도 좋아요."
        )
