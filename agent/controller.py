from __future__ import annotations
from pathlib import Path
from datetime import datetime
from .state import AgentState, Attempt
from .planner import plan
from .coder import propose_code
from .critic import revise
from .sandbox import run_pytest


def ensure_dir(p: Path) -> None:
    p.mkdir(parents=True, exist_ok=True)


def run_task(task_name: str, max_attempts: int = 3) -> AgentState:
    # Validate inputs
    if not task_name or not task_name.strip():
        raise ValueError("Task name cannot be empty")
    
    if max_attempts < 1:
        raise ValueError("Max attempts must be at least 1")
    
    task_dir = Path("tasks") / task_name
    spec_path = task_dir / "spec.md"
    solution_path = task_dir / "src" / "solution.py"

    # Validate task structure
    if not task_dir.exists():
        raise FileNotFoundError(f"Task directory not found: {task_dir}")
    
    if not spec_path.exists():
        raise FileNotFoundError(f"Spec file not found: {spec_path}")
    
    if not (task_dir / "tests").exists():
        raise FileNotFoundError(f"Tests directory not found: {task_dir / 'tests'}")

    state = AgentState(
        task_name=task_name,
        spec_path=str(spec_path),
        solution_path=str(solution_path),
        tests_dir=str(task_dir / "tests"),
        max_attempts=max_attempts,
    )

    try:
        # (Optional) Use plan result for logging/telemetry only
        _ = plan(spec_path)
    except Exception as e:
        print(f"Warning: Planning failed: {e}")

    for attempt_idx in range(1, max_attempts + 1):
        try:
            failing_trace = (
                state.last_attempt.trace
                if state.last_attempt and not state.last_attempt.passed
                else None
            )
            code = propose_code(spec_path, solution_path, failing_trace)
            
            if not code.strip():
                raise ValueError("Generated code is empty")

            result = run_pytest(task_dir, code)
            state.attempts.append(Attempt(code=code, passed=result.passed, trace=result.trace))

            # Save artifacts
            run_dir = (
                Path("outputs")
                / "runs"
                / f"{task_name}-{datetime.now().strftime('%Y%m%d-%H%M%S')}-{attempt_idx}"
            )
            ensure_dir(run_dir)
            (run_dir / "solution.py").write_text(code)
            (run_dir / "trace.txt").write_text(result.trace)

            if result.passed:
                break
            else:
                # Ask critic for a patch (full file replacement)
                try:
                    fixed_code = revise(Path(spec_path), code, result.trace)
                    if not fixed_code.strip():
                        print(f"Warning: Critic returned empty code on attempt {attempt_idx}")
                        continue
                    # Write fixed code back to pass into next iteration
                    Path(solution_path).write_text(fixed_code)
                except Exception as e:
                    print(f"Warning: Revision failed on attempt {attempt_idx}: {e}")
                    continue
                    
        except Exception as e:
            error_attempt = Attempt(
                code="",
                passed=False,
                trace=f"Attempt {attempt_idx} failed with error: {e}"
            )
            state.attempts.append(error_attempt)
            print(f"Error on attempt {attempt_idx}: {e}")
            if attempt_idx == max_attempts:
                break

    return state
