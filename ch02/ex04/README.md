# 📘 2.4 인증과 로그인 처리 (ch02_ex04)

이 예제는 FastAPI에서 OAuth2 Password Flow + JWT 기반 인증을 구현한 완전한 예제입니다.
bcrypt 해시, 토큰 생성, 사용자 검증, 역할 기반 접근 제어, 커스텀 데코레이터를 모두 포함합니다.

## 📦 구성 파일
- `auth_demo.py`: 전체 인증 로직 및 FastAPI 앱
- `README.md`: 실행 및 실습 가이드

## 🧩 필수 패키지 설치
```bash
pip install fastapi "uvicorn[standard]" passlib[bcrypt] python-jose[cryptography]
```

## 🚀 실행 방법 (Windows)
```bash
uvicorn auth_demo:app --reload
```

### 로그인 테스트
```bash
curl -X POST "http://127.0.0.1:8000/token" -d "username=alice&password=secret" -H "Content-Type: application/x-www-form-urlencoded"
```
응답 예시:
```json
{"access_token": "eyJhbGciOi...", "token_type": "bearer"}
```

### 보호된 엔드포인트 접근
```bash
curl -H "Authorization: Bearer <ACCESS_TOKEN>" http://127.0.0.1:8000/users/me
curl -H "Authorization: Bearer <ACCESS_TOKEN>" http://127.0.0.1:8000/admin-area
```

## 🔐 학습 포인트
1. OAuth2PasswordBearer + JWT로 인증 구현
2. bcrypt 비밀번호 해싱 및 검증
3. `Depends`로 인증 의존성 구성
4. 역할 기반 접근 제어 (RBAC)
5. 커스텀 `@login_required` 데코레이터
6. JWT 만료 및 무효화 전략 기본 개념
