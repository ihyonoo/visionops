import subprocess
from pathlib import Path


def stream_command_to_log(command: list[str], stdout_log_path: Path) -> int:
    """Run ``command``, streaming combined stdout/stderr to ``stdout_log_path``.

    Returns the process exit code. The log file's parent directory is created
    if needed.
    """
    stdout_log_path.parent.mkdir(parents=True, exist_ok=True)
    with stdout_log_path.open("w", encoding="utf-8") as log_file:
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
        )
        assert process.stdout is not None
        for line in process.stdout:
            log_file.write(line)
            log_file.flush()
        return process.wait()
