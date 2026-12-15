# 🎬 MY DAY, MY MOVIE

> 오늘도 영화 같은 하루

오늘 있었던 일을 입력하면 AI가 한 편의 영화로 재구성해 주는 일상 영화 제작 챗봇입니다.
대단한 하루가 아니어도 괜찮아요. 평범한 하루도 충분히 영화가 됩니다.

## 실행 방법

```bash
pip install -r requirements.txt
streamlit run app.py
```

실행 전에 `.env.example`을 `.env`로 복사하고 `GROQ_API_KEY`를 입력해 주세요.

## 기술 스택

Python · Streamlit · Groq API (`openai/gpt-oss-20b`)
