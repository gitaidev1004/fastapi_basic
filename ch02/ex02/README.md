# 📘 FastAPI 응답(Response) 처리 예제 (ch02_ex02)

이 예제는 FastAPI의 응답 처리 방식을 실습하기 위한 코드입니다.
다양한 응답 클래스(JSONResponse, ORJSONResponse, StreamingResponse 등), 상태 코드 제어,
응답 모델 검증(response_model) 및 문서화(alias, example)을 포함합니다.

## 📂 포함된 파일
- `ch02_ex02_response.py`: 전체 예제 코드

## 🚀 실행 방법
```bash
uvicorn ch02_ex02_response:app --reload
```

## 🔍 주요 학습 포인트
1. JSON 응답 기본 및 커스텀 직렬화
2. 파일/스트리밍 응답 처리
3. HTTP 상태 코드 제어 및 예외 처리
4. response_model 기반 데이터 검증 및 필터링
5. 문서화(alias, example) 활용
