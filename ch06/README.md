CH06 - 추천 시스템(Recommendation System)
==========================================================
이 프로젝트는 6장(추천 시스템)의 완전한 뼈대이며, ChatGPT를 사용하여 대화형으로 설명합니다.
다음이 포함되어 있습니다.
- FastAPI 애플리케이션 app.main
- 라우터, 서비스, SQLAlchemy 모델(로컬 데모용 sqlite)
- Jinja2 템플릿 및 정적 에셋(부트스트랩 플레이스홀더)
- 간단한 모의 모델 파일 및 유틸리티
- 테스트(pytest + selenium 예제)

실행 방법(Windows CMD):
cd path\to\ch07
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

참고:
- 이 뼈대는 로컬 테스트를 간소화하기 위해 PostgreSQL 대신 SQLite를 데모용으로 사용합니다.
- 프로덕션 환경에서 DB URL 및 종속성을 대체합니다.
