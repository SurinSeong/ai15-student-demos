# AI 심화캠프 15기 실습 코드

주차별 실습 코드와 실행 방법을 모았습니다.

```bash
git clone https://github.com/DevYeop/ai15-student-demos.git
```

## 전체 실습 공통 uv 환경

저장소 루트에서 다음 명령으로 모든 실습의 Python 패키지를 설치합니다.
Python 3.12를 사용하며, 공통 가상환경은 `demos/.venv`에 생성됩니다.

```bash
uv sync --project demos
source demos/.venv/bin/activate
python demos/week-02-monday-rag/examples/03_keyword_search.py
```

활성화한 뒤에는 각 실습 폴더로 이동해 `python` 또는 `streamlit run app.py`를 실행할 수 있습니다.
활성화 없이 실행하려면 저장소 루트에서 `uv run --project demos python <실습 파일 경로>`를 사용하세요.
수요일 폴더에는 배포용 `pyproject.toml`이 별도로 있으므로, 공통 환경을 사용할 때는
루트에서 위 명령을 실행하거나 활성화 후 `python`을 사용하세요.
VS Code Python 인터프리터는 `demos/.venv/bin/python`을 선택하세요.

공통 의존성은 `demos/pyproject.toml`, 설치 버전은 `demos/uv.lock`에서 관리합니다.
실습별 버전 차이가 있는 OpenAI와 LangGraph는 각각 3.65.0과 1.2.25로 통일했습니다.
Streamlit 1.62.0과 pdfplumber 0.11.11의 Pillow 요구 버전이 충돌하므로,
공통 환경에서는 Streamlit의 호환되는 1.x 버전을 사용합니다.
하위 폴더의 `requirements.txt`는 개별 설치용으로 유지합니다.
PDF 실습의 Node.js 패키지(`npm ci`), PDF 파일과 모델, API 키는 별도로 준비해야 합니다.
## AWS Activate 크레딧 신청 실습

이 저장소를 연 뒤 Codex에 `$aws-activate로 가상 신청을 연습해줘.`라고 입력하세요. Claude Code에서는 `/aws-activate 가상 신청을 연습해줘.`를 실행하세요. 가상 신청은 AWS 계정 없이 연습할 수 있습니다.

다른 프로젝트에서 쓰려면 [SKILL.md](.agents/skills/aws-activate/SKILL.md)를 내려받아 파일에 적힌 경로에 넣으세요.

## 수요일 가상환경 챗봇

VS Code의 **파일 → 폴더 열기**에서 내려받은 `ai15-student-demos`를 여세요. Claude Code 채팅에 “수요일 챗봇 실습 환경과 VS Code Python 실행 메뉴를 설정하고, 04번을 API 키 없이 샘플로 실행해 줘”라고 요청하거나 `/setup-wednesday-chatbot-env`를 입력하세요. 저장소 루트와 `demos/week-01-wednesday-chatbot` 어느 쪽에서 열어도 됩니다.

직접 진행하려면 [수요일 실습 README](demos/week-01-wednesday-chatbot/README.md)와 [VS Code에서 04번 예제 열기](demos/week-01-wednesday-chatbot/VSCODE.md)를 보세요.

## 토요일 다중 LLM 챗봇

VS Code에서 `demos/week-01-saturday-chatbot` 폴더를 여세요. 설치와 실행 방법은 [토요일 실습 README](demos/week-01-saturday-chatbot/README.md)에 있습니다. 설치가 막히면 Claude Code에서 `/setup-chatbot-env`를 실행하세요. 저장소 루트와 토요일 실습 폴더 어느 쪽에서 열어도 됩니다.

## 월요일 RAG 첫 실습

VS Code에서 `demos/week-02-monday-rag` 폴더를 여세요. NotebookLM에서 답의 인용을 확인한 뒤 FAQ 10개에서 원문을 찾아 Claude에 보내는 실습을 합니다. 03번 키워드 검색은 API 키 없이 실행할 수 있습니다. [월요일 실습 README](demos/week-02-monday-rag/README.md)

설치가 막히면 저장소 루트나 실습 폴더의 Claude Code에서 `/setup-monday-rag-env`를 입력하세요.
