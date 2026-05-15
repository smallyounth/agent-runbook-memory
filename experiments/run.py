from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from runbook_memory_demo import load_json, run_experiment, save_outputs, write_markdown_report


def main() -> None:
    data_dir = ROOT / "experiments" / "data"
    trajectory = load_json(data_dir / "trajectory.json")
    questions = load_json(data_dir / "questions.json")
    results = run_experiment(trajectory, questions)
    save_outputs(results, ROOT / "experiments" / "outputs")
    print(write_markdown_report(results))


if __name__ == "__main__":
    main()

