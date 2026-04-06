"""
바른자세 감시 시스템 - FastAPI 백엔드

웹캠 자세 감지 API
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from sqlalchemy import text
from app.db.database import engine, Base
import os
import sys

# 모듈 경로 추가
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.api import pose


@asynccontextmanager
async def lifespan(app: FastAPI):
    """애플리케이션 수명 주기 관리"""
    print("✅ 서버 시작")

    # 🔴 DB 연결 테스트
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            print("✅ Neon 데이터베이스 연결 성공!")
    except Exception as e:
        print(f"❌ DB 연결 실패: {e}")

    yield
    print("✅ 서버 종료")


# FastAPI 앱 생성
app = FastAPI(
    title="Posture Monitoring API",
    description="바른자세 감시 시스템 API",
    version="0.1.0",
    lifespan=lifespan
)

# CORS 설정 (Frontend localhost:5173 → Backend localhost:8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(pose.router, prefix="/api/pose", tags=["pose"])


@app.get("/")
async def read_root():
    """API 상태 확인"""
    return {
        "name": "Posture Monitoring API",
        "status": "running",
        "version": "0.1.0"
    }


@app.get("/health")
async def health_check():
    """헬스 체크"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
