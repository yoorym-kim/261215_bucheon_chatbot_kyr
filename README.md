# 🎬 MY DAY, MY MOVIE

> **"인생은 때론 영화보다 더 영화 같다"** 는 말, 들어보셨나요?

알람을 못 듣고 버스를 놓친 일도, 자려고 누웠다가 문득 떠올라 이불을 걷어찬 일도,
친구와 떡볶이 한 접시에 깔깔 웃은 일도, 정말 아무 일 없이 지나간 하루도.

모두 **내가 주인공인 영화**의 한 장면입니다. 대단한 하루가 아니어도 괜찮아요.
망한 하루는 블랙코미디로, 어이없는 하루는 시트콤으로, 잔잔한 하루는 드라마로 개봉하면 되니까요. 🍿

**MY DAY, MY MOVIE**는 오늘 있었던 일을 들려주면 AI 감독이 한 편의 영화로 만들어 주는 챗봇입니다.
억지로 감동을 짜내지 않고, 그날의 분위기를 그대로 살려 예고편처럼 들려드려요.

### ☘️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![Groq API](https://img.shields.io/badge/Groq_API-F55036?style=flat&logoColor=white)
![Gemini API](https://img.shields.io/badge/Gemini_API-8E75B2?style=flat&logo=googlegemini&logoColor=white)<br/>
![Qwen](https://img.shields.io/badge/Qwen-615CED?style=flat&logo=qwen&logoColor=white)
![gpt-oss](https://img.shields.io/badge/gpt--oss-10A37F?style=flat&logoColor=white)
![Claude Code](https://img.shields.io/badge/Claude_Code-D97757?style=flat&logo=claude&logoColor=white)

## 기능

- **일상 입력**: 오늘 있었던 일을 일기처럼 자유롭게 작성
- **장르 선택**: AI 자동 추천 또는 10개 장르 중 직접 선택
  (로맨스, 코미디, 시트콤, 청춘·성장, 드라마, 스릴러, 블랙코미디, 판타지, 공포, 다큐멘터리)
- **영화 제작**: 제목, 포스터 카피, 시놉시스, 등장인물, 명대사, 평론가 한줄평, 감독의 한마디 생성
- **장르별 예고편 말투**: 코미디는 능청스럽게, 스릴러는 느와르풍으로, 로맨스는 감성적으로
- **부가 콘텐츠**: 버튼을 누르면 평점, 관객 리뷰, 쿠키 영상, 엔딩 크레딧 공개
- **다른 장르로 다시 보기**: 같은 하루를 버튼 한 번으로 다른 장르의 영화로 재제작
- **블로그용 마크다운 복사**: 버튼 한 번으로 복사해 블로그에 붙여넣기 (일기 원문은 포함하지 않음)
- **무거운 하루 배려**: 상실이나 질병이 담긴 날은 어떤 장르를 골라도 차분한 드라마로 제작하고, 위험 신호가 보이면 영화 대신 상담전화 109를 안내

## 파일 구성

| 파일 | 역할 |
|---|---|
| `app.py` | 입력부터 결과까지 전체 흐름 (Streamlit) |
| `view.py` | 포스터와 영화 정보 화면, 디자인 |
| `movie.py` | 페르소나, 장르별 말투, 일기 분석, 영화와 부가 콘텐츠 생성 |
| `export.py` | 블로그용 마크다운 변환, 복사 버튼 |
| `ai.py` | AI 호출, 한도 초과 시 모델 자동 전환 |
| `.streamlit/config.toml` | 영화관 느낌의 어두운 테마 |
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
GEMINI_API_KEY=선택-사항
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
    A[일상 입력 + 장르 선택] --> B[일기 분석]
    B --> C{하루의 무게}
    C -- 위험 신호 --> H[상담전화 109 안내]
    C -- 무거운 하루 --> D[차분한 드라마로 제작]
    C -- 보통 --> E{이미 만든 장르?}
    E -- 예 --> G[저장된 영화 보여주기]
    E -- 아니오 --> F[장르별 예고편 말투로 제작]
    D --> R[영화 결과 화면]
    F --> R
    G --> R
    R -. 쿠키 영상까지 보기 .-> X[평점 · 리뷰 · 쿠키 영상 · 크레딧]
    R -. 블로그용 복사 .-> M[마크다운]
    R -. 다른 장르로 다시 보기 .-> E
```

## API 한도를 다 썼을 때

Groq 무료 한도는 **모델마다 따로** 계산됩니다. 그래서 한 모델이 막히면 기다리지 않고 다음 모델로 자동 전환합니다.

| 순서 | 영화 제작 | 일기 분석 | 부가 콘텐츠 |
|---|---|---|---|
| 1 | `qwen/qwen3.8-27b` | `openai/gpt-oss-20b` | Gemini |
| 2 | Gemini | `qwen/qwen3.8-27b` | `qwen/qwen3.8-27b` |
| 3 | `openai/gpt-oss-120b` | `openai/gpt-oss-120b` | `openai/gpt-oss-120b` |
| 4 | `openai/gpt-oss-20b` | Gemini | `openai/gpt-oss-20b` |

Gemini는 `GEMINI_API_KEY`가 있을 때만 사용합니다. 한자나 일본어가 섞인 답변, 중간에 잘린 답변도 실패로 보고 다음 모델로 넘어갑니다.
모두 막히면 오류 대신 잠시 후 다시 시도해 달라는 안내를 보여줍니다.

## 토큰 절약 방법

| 방법 | 효과 |
|---|---|
| 만든 영화를 저장해 두고 다시 보여주기 | 같은 장르를 다시 볼 때 0토큰 |
| 부가 콘텐츠는 버튼을 눌렀을 때만 생성 | 보지 않으면 편당 약 900토큰 절약 |
| 일기 분석은 한 번만 하고 재사용 | 다른 장르로 만들 때 분석 생략 |
| 고른 장르의 말투만 프롬프트에 포함 | 10개 장르 설명을 매번 보내지 않음 |
| 분석은 가벼운 모델이 담당 | 영화 제작 모델 호출이 편당 2회 → 1회 |
| 출력 토큰 상한, 일기 1,000자 제한 | 예상 밖의 과다 사용 방지 |

같은 일기로 측정한 결과 (답변 길이에 따라 조금씩 달라짐)

| 상황 | 적용 전 | 적용 후 |
|---|---|---|
| 첫 영화 (AI 자동 추천) | 2,640 | 2,353 |
| 다른 장르로 다시 만들기 | 2,044 | 1,793 |
| 이미 만든 장르 다시 보기 | 2,044 | 0 |

## 실행 화면

| 1. 오늘의 일상 입력 | 2. 영화 결과 |
|:---:|:---:|
| <img src="images/1_input.png" width="380" alt="일기가 입력된 화면"> | <img src="images/2_movie.png" width="380" alt="포스터와 시놉시스 화면"> |
| **3. 부가 콘텐츠** | **4. 블로그 복사 · 다른 장르로 다시 보기** |
| <img src="images/3_extras.png" width="380" alt="평점, 리뷰, 쿠키 영상, 엔딩 크레딧 화면"> | <img src="images/4_share.png" width="380" alt="마크다운 복사와 장르 선택 화면"> |

## 사용 모델

- 영화 제작: `qwen/qwen3.8-27b` (Groq API) — 비교한 모델 중 예고편 말투가 가장 자연스러움
- 일기 분석: `openai/gpt-oss-20b` (Groq API)
- 부가 콘텐츠, 영화 제작 예비: `gemini-flash-lite-latest` (Gemini API)
- 예비: `openai/gpt-oss-120b` (Groq API)
