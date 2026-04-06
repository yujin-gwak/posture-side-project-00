# 바른자세 감시 서비스 (Posture Monitoring Service)

웹캠 기반 실시간 자세 감지 및 경고 시스템

## 📋 프로젝트 개요

- **목표**: 웹캠으로 상반신 자세를 감지하여 부정확한 자세 시 알림 제공
- **기술**: MediaPipe + FastAPI + React + Claude API
- **개발 기간**: 2개월 (Phase 1-3)
- **개발자**: 2명

## 🎯 4단계 실행흐름

1. **로그인 및 온보딩**: 자연어 대화로 생활습관 파악 (LLM)
2. **바른자세 등록**: 웹캠으로 정확한 자세 촬영 및 저장
3. **실시간 모니터링**: 업무 중 웹캠으로 자세 감지
4. **경고 알림**: 등록자세와 다를 경우 즉시 알림

## 📁 폴더 구조

```
C:\SideProject/
├── backend/              # FastAPI + MediaPipe
│   ├── app/
│   │   ├── models/       # Pydantic + SQLAlchemy
│   │   ├── services/     # 자세 감지, 분석, LLM 로직
│   │   ├── api/          # REST API 엔드포인트
│   │   ├── utils/        # 보조 함수
│   │   └── db/           # DB 설정
│   ├── requirements.txt
│   ├── .env.example
│   └── main.py
├── frontend/             # React + Vite + Redux
│   ├── src/
│   │   ├── components/   # 웹캠, 자세 가이드, 경고
│   │   ├── pages/        # 로그인, 온보딩, 설정, 모니터링
│   │   ├── store/        # Redux Toolkit
│   │   ├── services/     # API 호출
│   │   ├── hooks/        # 웹캠, 자세 감지 훅
│   │   ├── types/        # TypeScript 타입
│   │   └── utils/        # Canvas, 자세 비교
│   ├── package.json
│   ├── vite.config.ts
│   └── tsconfig.json
└── shared/              # 공유 스키마
    └── pose_schema.json
```

## 🚀 시작하기

### Backend 설정
```bash
cd backend
python -m venv venv
source venv/Scripts/activate  # Windows
pip install -r requirements.txt
cp .env.example .env
# .env 파일에서 DATABASE_URL, ANTHROPIC_API_KEY 설정
python main.py
```

### Frontend 설정
```bash
cd frontend
npm install
npm run dev
```

## 📚 기술스택

| 항목 | 기술 |
|------|------|
| Frontend | TypeScript + React + Vite |
| Backend | Python + FastAPI |
| 자세 감지 | MediaPipe Pose |
| 상태관리 | Redux Toolkit (React) + Pydantic (FastAPI) |
| 데이터베이스 | PostgreSQL |
| LLM | Claude API (claude-3.5-sonnet) |
| 차트 | Recharts + ECharts |

## ✅ Phase 1 체크리스트 (MVP, 3주)

- [ ] MediaPipe 자세 감지 구현
- [ ] 자세 정규화 및 DB 저장
- [ ] 기준 자세 등록 API
- [ ] 실시간 자세 비교 로직
- [ ] 웹캠 스트림 UI
- [ ] 경고 팝업/사운드

## 📝 라이선스

MIT
