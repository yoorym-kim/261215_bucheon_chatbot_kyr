"""완성된 영화를 블로그용 마크다운으로 바꾸고 복사 버튼을 만드는 부분"""
import streamlit as st

from movie import GENRES


def movie_to_markdown(movie, extras=None):
    """AI를 다시 부르지 않고 이미 만든 영화 정보만 사용한다. 일기 원문은 넣지 않는다."""
    cast = "\n".join(f"- **{c['role']}**: {c['name']}" for c in movie["cast"])
    parts = [
        "# 🎬 때로는 인생이 영화보다 더 영화 같다",
        f"## 《{movie['title']}》",
        f"**장르:** {GENRES[movie['genre']]['emoji']} {movie['genre']}",
        f"> {movie['poster_copy']}",
        movie["logline"],
        f"### 🎞️ SYNOPSIS\n\n{movie['synopsis']}",
        f"### 🎭 CAST\n\n{cast}",
        f"### 💬 오늘의 명대사\n\n> \"{movie['quote']}\"",
    ]
    if "critic_review" in movie:
        parts.append(f"### 📰 평론가 한줄평\n\n{movie['critic_review']}")
    parts.append(f"### 🎬 감독의 한마디\n\n{movie['director_comment']}")
    if extras:
        reviews = "\n".join(f"- {'⭐' * r['stars']} {r['text']}" for r in extras["reviews"])
        credits = "\n".join(f"- **{c['role']}**: {c['name']}" for c in extras["credits"])
        parts += [
            f"### ⭐ 오늘의 평점\n\n**{extras['rating']:.1f} / 5.0** {extras['rating_comment']}",
            f"### 👥 관객 리뷰\n\n{reviews}",
            f"### 🍿 쿠키 영상\n\n{extras['cookie']}",
            f"### 🎬 ENDING CREDITS\n\n{credits}",
        ]
    parts.append("---")
    # 무거운 하루에는 평론도, 'THE END' 같은 마무리도 붙이지 않는다
    parts.append("*오늘도 수고했어. THE END.*" if "critic_review" in movie else "*MY DAY, MY MOVIE*")
    return "\n\n".join(parts) + "\n"


# 누르면 클립보드에 복사하고 결과를 버튼에 보여준다
copy_button = st.components.v2.component(
    "copy_markdown_button",
    html="<button type='button'>📋 블로그용 마크다운 복사</button>",
    css="""
    button {
        width: 100%; padding: 0.6rem 1rem; cursor: pointer;
        font: inherit; font-weight: 600; color: white;
        background: var(--st-primary-color); border: none; border-radius: 0.5rem;
    }
    button:hover { opacity: 0.9; }
    """,
    js="""
    export default function ({ parentElement, data }) {
        const button = parentElement.querySelector("button");
        const label = "📋 블로그용 마크다운 복사";
        let timer;
        button.textContent = label;
        button.onclick = async () => {
            try {
                await navigator.clipboard.writeText(data);
                button.textContent = "✅ 복사했어요! 블로그에 붙여넣으세요";
            } catch (e) {
                button.textContent = "복사하지 못했어요. 아래 미리보기에서 복사해 주세요";
            }
            clearTimeout(timer);
            timer = setTimeout(() => { button.textContent = label; }, 2500);
        };
        return () => clearTimeout(timer);
    }
    """,
)


def show_export(movie, extras=None):
    markdown = movie_to_markdown(movie, extras)
    st.subheader("📝 블로그에 남기기")
    copy_button(data=markdown, key=f"copy_{movie['genre']}")
    with st.expander("마크다운 미리보기"):
        st.code(markdown, language="markdown", wrap_lines=True)
