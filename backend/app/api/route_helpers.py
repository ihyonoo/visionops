from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models import Dataset, DatasetSplit, Project, TrainingRun


def require_project(
    db: Session,
    project_id: str,
    *,
    detail: str = "프로젝트를 찾을 수 없습니다.",
) -> Project:
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=detail)
    return project


def require_dataset(
    db: Session,
    project_id: str,
    dataset_id: str,
    *,
    detail: str = "Dataset not found",
    project_detail: str = "Project not found",
) -> Dataset:
    require_project(db, project_id, detail=project_detail)
    dataset = db.get(Dataset, dataset_id)
    if dataset is None or dataset.project_id != project_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=detail)
    return dataset


def require_split(
    db: Session,
    project_id: str,
    dataset_id: str,
    split_id: str,
    *,
    detail: str = "split을 찾을 수 없습니다.",
) -> DatasetSplit:
    require_dataset(db, project_id, dataset_id)
    split = db.get(DatasetSplit, split_id)
    if split is None or split.dataset_id != dataset_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=detail)
    return split


def require_training_run(
    db: Session,
    project_id: str,
    run_id: str,
    *,
    detail: str = "학습 실행을 찾을 수 없습니다.",
) -> TrainingRun:
    require_project(db, project_id)
    run = db.get(TrainingRun, run_id)
    if run is None or run.project_id != project_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=detail)
    return run
