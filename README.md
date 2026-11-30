# VisionOps

데이터셋 등록부터 YOLO 학습, 추론까지 로컬에서 한 화면으로 다루는 Computer Vision Ops 웹 플랫폼

**Object Detection** · 데이터셋 업로드, Train/Val/Test 분할, 학습 시작과 실시간 학습 터미널

<img src="assets/readme/demo-detection-train.gif" alt="Object Detection 프로젝트를 만들고 YOLO 데이터셋을 업로드한 뒤 split을 나눠 학습을 시작하는 화면" width="100%">

**학습 결과 · 추론** · 지표 차트와 결과 이미지 확인, 학습한 모델로 이미지 폴더 추론

<img src="assets/readme/demo-detection-inference.gif" alt="학습 결과의 지표 차트를 확인하고 학습한 모델로 이미지 폴더를 추론해 검출 결과를 보는 화면" width="100%">

**Image Classification** · 클래스 폴더 데이터셋 학습 결과와 이미지별 top-k 예측

<img src="assets/readme/demo-classification.gif" alt="Image Classification 프로젝트의 학습 결과와 이미지별 top-k 추론 결과 화면" width="100%">

<sub>데모 데이터: Ultralytics가 배포하는 COCO128, Imagenette(160px) 일부</sub>

---

## 목차

- [주요 기능](#주요-기능)
- [지원 task](#지원-task)
- [실행](#실행)
- [구성](#구성)
- [개발](#개발)

---

## 주요 기능

| 단계     | 기능                                                                              |
| ------ | ------------------------------------------------------------------------------- |
| 데이터셋   | YOLO 형식 폴더(`images/`, `labels/`, `data.yaml`) 업로드, 이미지·라벨·클래스 수 집계               |
| 분할     | Train/Val/Test 비율과 seed로 split 생성                                                 |
| 학습     | YOLO26 · YOLO12 · YOLO11 · YOLOv10 · YOLOv9 · YOLOv8 선택, hyperparameter preset, 실행할 YOLO CLI 명령 미리보기와 사전 점검 |
| 모니터링   | 실시간 학습 터미널, loss·품질 지표 차트, 결과 이미지, `best.pt`·`last.pt` 등 산출물 다운로드          |
| 추론     | 학습한 모델로 단일 이미지·폴더 추론, `conf`·`imgsz` 지정, 결과 이미지 확인                            |
| 알림     | 학습·추론 완료/실패 시 Slack · Discord · Telegram 알림                                      |
| 환경     | 학습 런타임(PyTorch · Ultralytics) 설치 상태 확인과 설치, 한국어/영어, 라이트/다크 테마                  |

---

## 지원 task

- **Object Detection**: YOLO detection 데이터셋(`images/`, `labels/`, `data.yaml`) 기반 학습/추론
- **Image Classification**: class folder 데이터셋(`train/class_name/*.jpg` 또는 `class_name/*.jpg`) 기반 YOLO classification 학습/추론

프로젝트 생성 시 task 유형을 선택한다. Classification은 YOLO26 · YOLO11 · YOLOv8의 `n/s/m/l/x` classification 모델(`*-cls`)과 custom `.pt` 경로를 지원하고, 결과는 이미지별 top-k class ranking과 top-1/top-5 accuracy 지표로 표시한다.

---

## 실행

필요: Python 3.11+, Node.js 18+

```bash
python3 -m venv .venv
.venv/bin/pip install -e "./backend[dev]"
(cd frontend && npm install)
npm run dev
```

- 브라우저에서 `http://127.0.0.1:5273` 접속 (API는 `http://127.0.0.1:8100`)
- `npm run dev`가 API 서버(uvicorn), 작업 worker, 프론트엔드(vite)를 함께 실행
- 기본으로 루트 `.venv/bin/python`을 사용함. 다른 Python은 `VISIONOPS_PYTHON=/path/to/python npm run dev`로 지정
- 학습·추론에 쓰는 PyTorch · Ultralytics는 앱 의존성과 분리된 관리형 런타임(`~/.visionops/runtime/venv`)에 설치됨. 화면 하단 `사용자 환경`에서 설치 상태 확인과 설치 가능
- DB(SQLite)와 데이터셋·학습·추론 산출물은 `backend/vision_ops_data/`에 저장됨. `VISIONOPS_DATABASE_URL`, `VISIONOPS_ARTIFACT_ROOT`로 변경 가능

---

## 구성

| 영역     | 구성                                                     |
| ------ | ------------------------------------------------------ |
| 백엔드    | Python 3.11+ · FastAPI · SQLAlchemy · SQLite           |
| Worker | DB 기반 job 큐 폴링, YOLO CLI를 subprocess로 실행                |
| 프론트엔드  | TypeScript · React 18 · Vite · TanStack Query · Recharts |
| 학습 런타임 | PyTorch · Ultralytics (관리형 venv)                       |

- 학습·추론은 HTTP 요청과 분리됨: API가 job을 큐에 넣고, worker가 YOLO CLI를 실행하며 출력을 실행 디렉터리의 로그 파일로 스트리밍
- 화면은 WebSocket 없이, 실행 중인 작업이 있을 때만 짧은 간격으로 폴링해 상태와 로그를 갱신

---

## 개발

```bash
(cd backend && pytest && ruff check .)      # 백엔드 테스트 · 린트
(cd frontend && npm test && npm run build)  # 프론트엔드 테스트 · 타입체크와 빌드
npm run test:dev-script                     # dev 오케스트레이터 스크립트 테스트
```
