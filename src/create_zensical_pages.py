from __future__ import annotations

import re
import sqlite3
from pathlib import Path

from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "euler.db"
SITE_DIR = ROOT / "zensical"


def clean_title(raw_title: str, problem_num: int) -> str:
    title = " ".join(raw_title.split())
    title = re.sub(r"(?<=\d)\s+(?=\d)", "", title)
    title = re.sub(
        rf"^Problem\s+{problem_num}\s*[:.-]?\s*",
        "",
        title,
        flags=re.IGNORECASE,
    )
    return title or f"Problem {problem_num}"


def extract_problem(html_content: str, problem_num: int) -> tuple[str, str]:
    soup = BeautifulSoup(html_content, "html.parser")
    title_element = soup.find("h2")
    problem_div = soup.find("div", class_="problem_content")

    title = (
        clean_title(title_element.get_text("", strip=True), problem_num)
        if title_element
        else f"Problem {problem_num}"
    )
    problem_content = str(problem_div) if problem_div else '<div class="problem_content"></div>'
    return title, problem_content


def notebook_path(problem_num: int) -> str:
    start = 1 if problem_num <= 25 else 26
    end = 25 if problem_num <= 25 else 50
    return f"../src/Euler_Problems_{start}_{end}.ipynb"


def difficulty(problem_num: int) -> int:
    # Project Euler difficulty is not in euler.db yet. This placeholder keeps
    # the page shape stable until the column is added and backfilled.
    return 0 if problem_num in {1, 2} else 5


def notebook_status(solved: int | None) -> str:
    return "Complete" if solved else "Unstarted"


def build_page(start: int = 1, end: int = 50) -> str:
    with sqlite3.connect(DB_PATH) as con:
        rows = con.execute(
            """
            SELECT problem_num, solved, html_content
            FROM problems
            WHERE problem_num BETWEEN ? AND ?
            ORDER BY problem_num
            """,
            (start, end),
        ).fetchall()

    problems = []
    for problem_num, solved, html_content in rows:
        title, content = extract_problem(html_content or "", problem_num)
        problems.append(
            {
                "num": problem_num,
                "title": title,
                "difficulty": difficulty(problem_num),
                "status": notebook_status(solved),
                "notebook": notebook_path(problem_num),
                "content": content,
            }
        )

    completed = sum(1 for problem in problems if problem["status"] == "Complete")
    lines = [
        "---",
        f"title: Problems {start}-{end}",
        "---",
        "",
        f"# Problems {start}-{end}",
        "",
        f"{completed} of {len(problems)} complete",
        "",
        "| Problem | Problem title | Difficulty | Notebook |",
        "| ---: | --- | ---: | --- |",
    ]

    for problem in problems:
        lines.append(
            f"| {problem['num']} | [{problem['title']}](#problem-{problem['num']}) "
            f"| {problem['difficulty']} | [{problem['status']}]({problem['notebook']}) |"
        )

    lines.append("")

    for problem in problems:
        lines.extend(
            [
                f'<a id="problem-{problem["num"]}"></a>',
                f"## [{problem['num']}. {problem['title']}](./problem-{problem['num']}.md)",
                "",
                f"Difficulty: {problem['difficulty']}  ",
                f"Notebook: [{problem['status']}]({problem['notebook']})",
                "",
                problem["content"],
                "",
            ]
        )

    return "\n".join(lines)


def main() -> None:
    SITE_DIR.mkdir(exist_ok=True)
    output_path = SITE_DIR / "problems-1-50.md"
    output_path.write_text(build_page(), encoding="utf-8", newline="\n")
    print(f"Wrote {output_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
