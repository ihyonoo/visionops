from dataclasses import dataclass
from pathlib import Path
from typing import Any

from app.services.process import stream_command_to_log
from app.services.runtime import runtime_yolo_executable


@dataclass(frozen=True)
class InferenceResult:
    exit_code: int
    output_dir: Path
    stdout_log_path: Path


def build_yolo_predict_command(
    *,
    task_type: str = "detection",
    model_path: Path,
    input_path: Path,
    output_dir: Path,
    config: dict[str, Any] | None = None,
    yolo_executable: str = "yolo",
) -> list[str]:
    values = {"conf": 0.25, "imgsz": 640}
    values.update(config or {})
    if task_type == "classification":
        # classify predict has no conf threshold; save_txt writes the top-k ranking,
        # and save=True (default) writes an annotated result image per input.
        return [
            yolo_executable,
            "classify",
            "predict",
            f"model={model_path}",
            f"source={input_path}",
            f"imgsz={values['imgsz']}",
            f"project={output_dir.parent}",
            f"name={output_dir.name}",
            "save=True",
            "save_txt=True",
            "exist_ok=True",
        ]
    return [
        yolo_executable,
        "detect",
        "predict",
        f"model={model_path}",
        f"source={input_path}",
        f"conf={values['conf']}",
        f"imgsz={values['imgsz']}",
        f"project={output_dir.parent}",
        f"name={output_dir.name}",
        "save=True",
        "save_txt=True",
        "save_conf=True",
        "exist_ok=True",
    ]


def run_yolo_inference(
    *,
    task_type: str = "detection",
    model_path: Path,
    input_path: Path,
    output_dir: Path,
    config: dict[str, Any] | None = None,
    yolo_executable: str | None = None,
) -> InferenceResult:
    stdout_log_path = output_dir / "logs" / "stdout.log"
    command = build_yolo_predict_command(
        yolo_executable=yolo_executable or runtime_yolo_executable(),
        task_type=task_type,
        model_path=model_path,
        input_path=input_path,
        output_dir=output_dir,
        config=config,
    )

    exit_code = stream_command_to_log(command, stdout_log_path)

    return InferenceResult(
        exit_code=exit_code,
        output_dir=output_dir,
        stdout_log_path=stdout_log_path,
    )
