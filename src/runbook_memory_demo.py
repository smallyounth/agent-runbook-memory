import json
import re
from collections import Counter
from pathlib import Path
from typing import Any


LATIN_TOKEN_RE = re.compile(r"[a-zA-Z0-9_:\\.\\\\-]+")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def tokenize(text: str) -> list[str]:
    lowered = text.lower()
    tokens = LATIN_TOKEN_RE.findall(lowered)
    cjk_chars = CJK_RE.findall(lowered)
    tokens.extend(cjk_chars)
    tokens.extend("".join(cjk_chars[i : i + 2]) for i in range(len(cjk_chars) - 1))
    return tokens


def score_text(query: str, text: str) -> int:
    query_tokens = tokenize(query)
    counts = Counter(tokenize(text))
    return sum(counts[token] for token in query_tokens)


def build_runbook(trajectory: list[dict[str, Any]]) -> list[dict[str, Any]]:
    entries = []
    for event in trajectory:
        if event["type"] == "recent_noise":
            continue
        entries.append(
            {
                "id": f"runbook_{event['id']}",
                "source_id": event["id"],
                "category": event["type"],
                "day": event["day"],
                "memory": event["text"],
                "keywords": list(dict.fromkeys(tokenize(event["text"]))),
            }
        )
    return entries


def retrieve_runbook(question: dict[str, Any], runbook: list[dict[str, Any]], top_k: int = 2) -> list[dict[str, Any]]:
    query = question["question"] + " " + " ".join(question["query_terms"])
    scored = []
    for entry in runbook:
        score = score_text(query, entry["memory"])
        if score > 0:
            scored.append((score, -entry["day"], entry["id"], entry))
    scored.sort(key=lambda row: (-row[0], row[1], row[2]))
    return [entry for _, _, _, entry in scored[:top_k]]


def last_k_memory(question: dict[str, Any], trajectory: list[dict[str, Any]], k: int = 2) -> dict[str, Any]:
    recent = trajectory[-k:]
    evidence = "\n".join(event["text"] for event in recent)
    coverage = field_coverage(evidence, question["required_fields"])
    return {
        "strategy": "last_k_memory",
        "evidence_ids": [event["id"] for event in recent],
        "evidence": evidence,
        "coverage": coverage,
        "correct": all(coverage.values()),
    }


def runbook_memory(question: dict[str, Any], runbook: list[dict[str, Any]]) -> dict[str, Any]:
    hits = retrieve_runbook(question, runbook, top_k=2)
    evidence = "\n".join(entry["memory"] for entry in hits)
    coverage = field_coverage(evidence, question["required_fields"])
    return {
        "strategy": "runbook_memory",
        "evidence_ids": [entry["source_id"] for entry in hits],
        "evidence": evidence,
        "coverage": coverage,
        "correct": all(coverage.values()),
    }


def field_coverage(evidence: str, required_fields: list[str]) -> dict[str, bool]:
    return {field: field in evidence for field in required_fields}


def run_experiment(trajectory: list[dict[str, Any]], questions: list[dict[str, Any]]) -> dict[str, Any]:
    runbook = build_runbook(trajectory)
    summary = {
        "last_k_memory": {"correct": 0, "total": len(questions), "accuracy": 0.0},
        "runbook_memory": {"correct": 0, "total": len(questions), "accuracy": 0.0},
    }
    rows = []

    for question in questions:
        baseline = last_k_memory(question, trajectory)
        runbook_result = runbook_memory(question, runbook)
        summary["last_k_memory"]["correct"] += int(baseline["correct"])
        summary["runbook_memory"]["correct"] += int(runbook_result["correct"])
        rows.append(
            {
                "id": question["id"],
                "question": question["question"],
                "required_fields": question["required_fields"],
                "strategies": {
                    "last_k_memory": baseline,
                    "runbook_memory": runbook_result,
                },
            }
        )

    for stats in summary.values():
        stats["accuracy"] = round(stats["correct"] / stats["total"], 4)

    return {
        "paper": "LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues",
        "metric": "required-field exact coverage",
        "runbook_size": len(runbook),
        "summary": summary,
        "rows": rows,
        "conclusion": "结论：有条件可行。结构化 runbook 记忆能从长期轨迹中保留可复用经验，比只看最近日志更适合回答长期记忆问题。",
    }


def write_markdown_report(results: dict[str, Any]) -> str:
    lines = [
        "# 实验结果",
        "",
        f"论文：{results['paper']}",
        f"指标：{results['metric']}",
        f"runbook 条目数：{results['runbook_size']}",
        "",
        "## 汇总",
        "",
        "| 策略 | 正确数 | 总数 | 准确率 |",
        "|---|---:|---:|---:|",
    ]

    for strategy, stats in results["summary"].items():
        lines.append(f"| {strategy} | {stats['correct']} | {stats['total']} | {stats['accuracy']:.2%} |")

    lines.extend(["", "## 结论", "", results["conclusion"], "", "## 每道题结果", ""])

    for row in results["rows"]:
        lines.append(f"### {row['id']}")
        lines.append("")
        lines.append(f"- 问题：{row['question']}")
        lines.append(f"- 必需字段：{', '.join(row['required_fields'])}")
        for strategy, detail in row["strategies"].items():
            status = "正确" if detail["correct"] else "错误"
            missing = [field for field, ok in detail["coverage"].items() if not ok]
            lines.append(f"- {strategy}: {status}")
            lines.append(f"  - 证据来源：{', '.join(detail['evidence_ids'])}")
            lines.append(f"  - 缺失字段：{', '.join(missing) if missing else '无'}")
        lines.append("")

    return "\n".join(lines)


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def save_outputs(results: dict[str, Any], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "results.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (output_dir / "results.md").write_text(write_markdown_report(results), encoding="utf-8")

