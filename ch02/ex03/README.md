# 📘 2.3 비동기 처리와 성능 (ch02_ex03)

이 예제는 FastAPI에서의 비동기(async/await) 처리와 성능 최적화를 실습하기 위한 코드 모음입니다.
각 파일은 동기/비동기 비교, asyncio 기초, httpx 비동기 요청, async DB 접근, 블로킹 회피를 포함합니다.

## 📂 구성 파일
- `ch02_ex03_sync_async.py`: 동기 vs 비동기 비교
- `ch02_ex03_asyncio_basic.py`: asyncio 기본 (이벤트 루프, 코루틴)
- `ch02_ex03_gather_task.py`: gather / create_task 예제
- `ch02_ex03_httpx.py`: 비동기 HTTP 요청(httpx)
- `ch02_ex03_db.py`: asyncpg + SQLAlchemy 비동기 DB 접근
- `ch02_ex03_blocking.py`: 블로킹 코드 회피(asyncio.to_thread)
- `README.md`: 실행 가이드

## 🚀 실행 방법
```bash
uvicorn ch02_ex03_sync_async:app --reload
uvicorn ch02_ex03_httpx:app --reload
uvicorn ch02_ex03_blocking:app --reload
```

## ⚡ 학습 포인트
1. async/await의 동작 원리와 성능 효과
2. asyncio.gather / create_task로 병렬 I/O 수행
3. 비동기 HTTP, DB, 파일 I/O 처리
4. 블로킹 호출 회피 (asyncio.to_thread)
5. FastAPI에서 안전한 비동기 코드 작성 패턴
6. 부하 테스트와 튜닝 팁 (워커 수, 커넥션 풀, 캐싱 등)
