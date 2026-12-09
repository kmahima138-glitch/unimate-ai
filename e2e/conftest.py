import os
import subprocess
import sys
import time
from pathlib import Path

import pytest
import requests

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_BASE_URL = "http://127.0.0.1:8000"


def _wait_for_health(base_url: str, proc: subprocess.Popen | None = None, timeout: float = 30.0) -> None:
    """Poll /api/health until the server responds healthy, process exits, or timeout expires."""
    deadline = time.monotonic() + timeout
    last_error = None
    session = requests.Session()
    session.trust_env = False
    while time.monotonic() < deadline:
        if proc is not None and proc.poll() is not None:
            raise RuntimeError(f"UniMate AI server exited early with code {proc.returncode}")
        try:
            res = session.get(f"{base_url}/api/health", timeout=2.0)
            if res.status_code == 200 and res.json().get("status") == "healthy":
                return
            last_error = f"HTTP {res.status_code}: {res.text[:200]}"
        except requests.RequestException as exc:
            last_error = exc
        time.sleep(0.4)
    raise RuntimeError(f"UniMate AI server did not become healthy at {base_url}: {last_error}")


@pytest.fixture(scope="session")
def server_url(tmp_path_factory: pytest.TempPathFactory):
    """Provide the live UniMate AI URL, starting an isolated local server if needed."""
    external_url = os.environ.get("UNIMATE_E2E_BASE_URL")
    if external_url:
        _wait_for_health(external_url.rstrip("/"))
        yield external_url.rstrip("/")
        return

    data_dir = tmp_path_factory.mktemp("unimate_e2e_data")
    upload_dir = data_dir / "uploads"
    chroma_dir = data_dir / "chromadb"
    upload_dir.mkdir(parents=True, exist_ok=True)
    chroma_dir.mkdir(parents=True, exist_ok=True)

    env = os.environ.copy()
    env.update(
        {
            "HOST": "127.0.0.1",
            "PORT": "8000",
            "DATA_DIR": str(data_dir),
            "DB_URL": f"sqlite:///{data_dir / 'unimate.db'}",
            "UPLOAD_DIR": str(upload_dir),
            "CHROMA_PERSIST_DIR": str(chroma_dir),
            "GEMINI_API_KEY": "",
            "PYTHONUNBUFFERED": "1",
        }
    )

    log_path = data_dir / "server.log"
    log_file = log_path.open("w", encoding="utf-8")

    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "backend.app.main:app",
            "--host",
            "127.0.0.1",
            "--port",
            "8000",
        ],
        cwd=str(PROJECT_ROOT),
        env=env,
        stdout=log_file,
        stderr=subprocess.STDOUT,
        text=True,
    )

    try:
        _wait_for_health(DEFAULT_BASE_URL, proc=proc)
        yield DEFAULT_BASE_URL
    except Exception:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        log_file.close()
        output = log_path.read_text(encoding="utf-8", errors="replace")
        raise RuntimeError(f"Failed to start UniMate AI server.\nServer output:\n{output}")
    finally:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.kill()
        if not log_file.closed:
            log_file.close()
