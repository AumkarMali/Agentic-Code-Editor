from __future__ import annotations
import subprocess
import tempfile
import shutil
from pathlib import Path
from typing import Tuple


class TestResult:
    def __init__(self, passed: bool, trace: str):
        self.passed = passed
        self.trace = trace


def run_pytest(task_dir: Path, solution_code: str, timeout_s: int = 10) -> TestResult:
    # Temporary sandbox
    tmp = Path(tempfile.mkdtemp(prefix="agent_run_"))
    try:
        # Validate inputs
        if not task_dir.exists():
            raise FileNotFoundError(f"Task directory not found: {task_dir}")
        
        if not solution_code.strip():
            raise ValueError("Solution code cannot be empty")
        
        # Create test and source directories
        (tmp / "tests").mkdir(parents=True, exist_ok=True)
        (tmp / "src").mkdir(parents=True, exist_ok=True)

        # Write solution file
        (tmp / "src" / "solution.py").write_text(solution_code)

        # Copy all test files
        tests_dir = task_dir / "tests"
        if not tests_dir.exists():
            raise FileNotFoundError(f"Tests directory not found: {tests_dir}")
        
        test_files = list(tests_dir.rglob("*.py"))
        if not test_files:
            raise FileNotFoundError(f"No test files found in {tests_dir}")
        
        for p in test_files:
            rel = p.relative_to(tests_dir)
            dst = tmp / "tests" / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(p.read_text())

        # Run pytest quietly
        cmd = ["python", "-m", "pytest", "-q", str(tmp / "tests")]
        try:
            proc = subprocess.run(
                cmd, capture_output=True, text=True, timeout=timeout_s, cwd=tmp
            )
        except subprocess.TimeoutExpired:
            return TestResult(False, f"Test execution timed out after {timeout_s} seconds")
        except FileNotFoundError:
            return TestResult(False, "pytest not found. Please install pytest.")

        passed = proc.returncode == 0
        trace = (proc.stdout or "") + "\n" + (proc.stderr or "")
        return TestResult(passed, trace)

    except Exception as e:
        return TestResult(False, f"Sandbox execution failed: {e}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
