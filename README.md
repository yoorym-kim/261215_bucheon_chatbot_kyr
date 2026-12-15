# 261215_bucheon_chatbot_kyr

**🎬 MY DAY, MY MOVIE — 오늘도 영화 같은 하루**

Groq API로 만든 일상 영화 제작 챗봇입니다.
오늘 있었던 일을 입력하면 AI 감독이 한 편의 영화로 개봉해 줍니다.
지각하고, 밥 먹고, 친구랑 수다 떤 평범한 하루도 충분히 영화가 됩니다.

## 기능

- **일상 입력**: 오늘 있었던 일을 일기처럼 자유롭게 작성
- **장르 선택**: AI 자동 추천 또는 10개 장르 중 직접 선택
  (로맨스, 코미디, 시트콤, 청춘·성장, 드라마, 스릴러, 블랙코미디, 판타지, 공포, 다큐멘터리)
- **영화 제작**: 제목, 포스터 카피, 시놉시스, 등장인물, 명대사, 평론가 한줄평, 감독의 한마디 생성
- **장르별 예고편 말투**: 코미디는 능청스럽게, 스릴러는 느와르풍으로, 로맨스는 감성적으로
- **무거운 하루 배려**: 상실이나 질병이 담긴 날은 어떤 장르를 골라도 차분한 드라마로 제작

## 파일 구성

| 파일 | 역할 |
|---|---|
| `app.py` | 화면 구성 (Streamlit) |
| `movie.py` | 페르소나, 장르별 말투, Groq API 호출 |
| `requirements.txt` | 필요한 라이브러리 목록 |
| `.env.example` | API 키 입력 양식 |
| `.gitignore` | `.env` 등 깃에 올리지 않을 목록 |

## 설치

```bash
git clone https://github.com/yoorym-kim/261215_bucheon_chatbot_kyr.git
cd 261215_bucheon_chatbot_kyr
pip install -r requirements.txt
```

## API 키 설정

1. [console.groq.com](https://console.groq.com)에서 API 키를 발급받습니다.
2. `.env.example`을 복사해 `.env` 파일을 만들고 키를 넣습니다.

```
GROQ_API_KEY=gsk_여기에-본인-키
```

> `.env`는 `.gitignore`에 등록되어 있어 깃허브에 올라가지 않습니다.

## 실행

```bash
streamlit run app.py
```

브라우저에서 `http://localhost:8501`이 열립니다. 종료는 터미널에서 `Ctrl + C`.

## 동작 흐름도 (Flowchart)

```mermaid
flowchart TD
    A[오늘의 일상 입력] --> B[장르 선택]
    B --> C{무거운 하루인가?}
    C -- 예 --> D[차분한 드라마로 제작]
    C -- 아니오 --> E{장르를 직접 골랐나?}
    E -- 예 --> F[고른 장르의 말투로 제작]
    E -- 아니오 --> G[AI가 장르를 추천해 제작]
    D --> H[영화 결과 화면]
    F --> H
    G --> H
    H -. 다른 장르로 다시 만들기 .-> B
```

## 실행 화면

![영화 결과 화면](images/result.png)

![평론가 한줄평과 감독의 한마디](images/result_2.png)

## 사용 모델

- `qwen/qwen3.8-27b` (Groq API)
- `gpt-oss-20b`, `gpt-oss-120b`와 비교해 예고편 말투가 가장 자연스러운 모델을 골랐습니다.
