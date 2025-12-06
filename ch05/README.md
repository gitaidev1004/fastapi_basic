5장 - 판매 분석 웹 애플리케이션(최소 데모)
---------------------------------------------------------
이 아카이브에는 대화에서 설명된 5장 프로젝트 구조의 최소 실행 가능 데모가 포함되어 있습니다.
실행 방법(Windows CMD):
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
참고:
- Prophet에는 추가 시스템 종속성이 필요할 수 있습니다. 해당 종속성이 없으면 예측 엔드포인트에서 빈 프레임이 반환됩니다.
- 이는 스캐폴드입니다. 전체 기능을 사용하려면 models/ 아래의 모델 파일과 models/*.pkl 아래의 훈련된 모델 파일을 교체하십시오.
