import typer
from rich import print
from agent.controller import run_task


app = typer.Typer()


@app.command()
def run(task: str = "two_sum", max_attempts: int = 3):
    state = run_task(task, max_attempts=max_attempts)
    last = state.last_attempt

    if last and last.passed:
        print(f"[bold green]PASSED[/]: {task} in {len(state.attempts)} attempt(s)")
    else:
        print(f"[bold red]FAILED[/]: {task} after {len(state.attempts)} attempt(s)")


if __name__ == "__main__":
    app()
