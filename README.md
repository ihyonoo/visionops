# VisionOps

VisionOps는 로컬 우선 Computer Vision Ops 웹 플랫폼입니다.

## 지원 task

- **Object Detection**: YOLO detection 데이터셋(`images/`, `labels/`, `data.yaml`) 기반 학습/추론
- **Image Classification**: class folder 데이터셋(`train/class_name/*.jpg` 또는 `class_name/*.jpg`) 기반 YOLO classification 학습/추론

프로젝트 생성 시 task 유형을 선택합니다. Classification MVP는 YOLO26 · YOLO11 · YOLOv8의 `n/s/m/l/x` classification 모델(`*-cls`)과 custom `.pt` 경로를 지원하며, 결과는 이미지별 top-k class ranking과 top-1/top-5 accuracy 지표로 표시됩니다.

## 개발 실행

루트 디렉터리에서 다음 명령을 실행하면 백엔드 API, 작업 worker, 프론트엔드가 함께 켜집니다.

```bash
npm run dev
```

이 명령은 기본적으로 루트 `.venv/bin/python`을 사용합니다. 다른 Python을 써야 하면 `VISIONOPS_PYTHON=/path/to/python npm run dev`처럼 지정할 수 있습니다.
