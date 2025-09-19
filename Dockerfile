# 1. Python 베이스 이미지
FROM python:3.10-slim

# 2. 기본 툴 설치
RUN apt-get update && apt-get install -y \
    sqlite3 \
    build-essential \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# 3. 작업 디렉토리
WORKDIR /app

# 4. Python 패키지 설치
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. 코드 복사
COPY . .

# 6. 실행 커맨드 (예시: 학습 스크립트 실행)
CMD ["uvicorn","app:app","--host","0.0.0.0","--port","8000"]

