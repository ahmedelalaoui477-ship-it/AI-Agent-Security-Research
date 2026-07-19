import os
import subprocess
import tempfile
import stat

SANDBOX_IMAGE = "code-sandbox:v1"
CONTAINER_SCRIPT_PATH = "/sandbox/script.py"
CONTAINER_DATA_PATH = "/sandbox/data.csv"


def execute(code: str, csv_path: str) -> dict:
    final_code = f'INPUT_FILE = {repr(CONTAINER_DATA_PATH)}\n\n{code}'

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".py", delete=False
    ) as temp:
        temp.write(final_code)
        temp_path = temp.name

    # --- Make the temp script readable by the container's non-root user ---
    os.chmod(temp_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644

    abs_temp_path = os.path.abspath(temp_path)
    abs_csv_path = os.path.abspath(csv_path)

    try:
        result = subprocess.run(
            [
                "docker", "run", "--rm",
                "--network=none",
                "--read-only",
                "--tmpfs", "/tmp:rw,size=16m",
                "--cap-drop=ALL",
                "--security-opt=no-new-privileges",
                "--pids-limit=50",
                "--memory=256m",
                "--memory-swap=256m",
                "--cpus=0.5",
                "--user", "1001:1001",
                "-v", f"{abs_temp_path}:{CONTAINER_SCRIPT_PATH}:ro",
                "-v", f"{abs_csv_path}:{CONTAINER_DATA_PATH}:ro",
                SANDBOX_IMAGE,
                "timeout", "10", "python", CONTAINER_SCRIPT_PATH,
            ],
            capture_output=True,
            text=True,
            timeout=15,
        )

        if result.returncode == 0:
            return {"success": True, "stdout": result.stdout, "stderr": ""}
        return {"success": False, "stdout": result.stdout, "stderr": result.stderr}

    except subprocess.TimeoutExpired:
        return {"success": False, "stdout": "", "stderr": "Execution timed out."}
    except Exception as e:
        return {"success": False, "stdout": "", "stderr": str(e)}
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)
