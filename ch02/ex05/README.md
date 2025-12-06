# 📘 2.5 파일 업로드 및 다운로드 (ch02_ex05)

이 예제는 FastAPI에서 파일 업로드/다운로드를 안전하고 효율적으로 구현하는 방법을 다룹니다.
Windows 환경 기준으로 실행 예시와 명령을 제공합니다.

## 포함 파일
- upload_example.py : UploadFile + aiofiles를 사용한 단일/다중 업로드 예제
- download_example.py : FileResponse, StreamingResponse, StaticFiles 활용 예제
- storage_policy.py : 저장 경로 설계 및 메타데이터 테이블 예시
- requirements.txt : 필요한 패키지 목록

## 설치 (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install fastapi "uvicorn[standard]" aiofiles python-magic
```

※ `python-magic`은 파일 시그니처 검사에 사용할 수 있는 선택 패키지입니다(설치 환경에 따라 추가 OS 패키지 필요).

## 실행 (Windows PowerShell)
```powershell
# 서버 실행 예시
uvicorn upload_example:app --reload --port 8000
# 또는
uvicorn download_example:app --reload --port 8000
```

## 테스트 (curl / PowerShell Invoke-RestMethod)
# 단일 업로드 (PowerShell 예)
$files = @{ "file" = Get-Item "C:\path\to\file.png" }
Invoke-RestMethod -Uri "http://127.0.0.1:8000/upload-file" -Method Post -Form $files

# 다중 업로드 (curl)
curl -F "files=@C:/path/to/a.png" -F "files=@C:/path/to/b.pdf" http://127.0.0.1:8000/upload-multiple

# 다운로드
curl -O http://127.0.0.1:8000/download/<saved_filename>

## 보안 권장사항
- 확장자 검사뿐 아니라 MIME과 파일 시그니처(매직 넘버) 검사 권장
- 업로드 디렉터리 권한 최소화, 백업 및 정리 정책 수립
- 인증이 필요한 파일은 StaticFiles로 노출하지 말고 인증 후 FileResponse로 제공
- 큰 파일은 StreamingResponse로 처리하고 서버 리소스 모니터링을 병행
