import random

from data_loader import HistoricalEvent
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt

console = Console()


def normalize(s: str) -> str:
    return s.strip().replace("年", "").replace(" ", "").replace("\u3000", "")


def check_year_answer(user_input: str, correct_time: str) -> bool:
    user = normalize(user_input)
    correct = normalize(correct_time)
    return user == correct or (len(user) > 0 and (user in correct or correct in user))


class Quiz:
    def __init__(self, data: list[HistoricalEvent]):
        self.data = data

    def _build_pool(self):
        pairs = []
        for entry in self.data:
            for e in entry.events:
                pairs.append((entry.time, e))
        return pairs

    def run(self, num_questions: int = 10):
        pool = self._build_pool()
        random.shuffle(pool)
        pool = pool[:num_questions]

        stats = {k: {"attempts": 0, "errors": 0} for k in pool}

        console.clear()

        groups = [pool[i:i + 10] for i in range(0, len(pool), 10)]

        for g_idx, group in enumerate(groups, 1):
            wrong = list(group)
            round_num = 1

            while wrong:
                console.print(
                    f"\n[bold cyan]═══ 第 {g_idx} 组 / 共 {len(groups)} 组 · 第 {round_num} 轮 ═══[/]"
                )
                new_wrong = []

                for i, (time, event) in enumerate(wrong, 1):
                    key = (time, event)
                    stats[key]["attempts"] += 1

                    console.print(f"\n[bold cyan]第 {i}/{len(wrong)} 题[/]")
                    console.print(f"[white]「{event}」发生在哪一年？[/]")
                    answer = Prompt.ask("[bold green]你的答案")
                    correct = check_year_answer(answer, time)

                    if i < len(wrong):
                        console.clear()

                    if correct:
                        console.print("[bold green]✓ 正确！[/]")
                    else:
                        console.print(
                            f"[bold red]✗ 错误！正确答案: {time}[/]"
                        )
                        stats[key]["errors"] += 1
                        new_wrong.append((time, event))

                wrong = new_wrong
                round_num += 1

                if wrong:
                    console.print(
                        f"\n[bold yellow]该组还有 {len(wrong)} 道错题需要重做[/]"
                    )
                    Prompt.ask("按 Enter 继续")
                    console.clear()

        console.clear()
        self._show_summary(stats)

    def _show_summary(self, stats: dict):
        total_q = len(stats)
        total_attempts = sum(s["attempts"] for s in stats.values())
        total_errors = sum(s["errors"] for s in stats.values())

        console.print("[bold yellow]═══════════════ 答题结束 ═══════════════[/]")
        console.print(f"题目总数: [bold]{total_q}[/]")
        console.print(f"总答题次数: [bold]{total_attempts}[/]")
        console.print(f"总错误次数: [bold red]{total_errors}[/]")
        console.print(f"[bold cyan]{'═' * 44}[/]")

        multi_attempt = [(k, v) for k, v in stats.items() if v["attempts"] > 1]
        if multi_attempt:
            table = Table(
                title="需重做的题目", style="yellow"
            )
            table.add_column("事件", style="white")
            table.add_column("年份", style="green")
            table.add_column("尝试次数", style="cyan", justify="right")
            for (time, event), s in sorted(
                multi_attempt, key=lambda x: -x[1]["attempts"]
            ):
                table.add_row(event, time, str(s["attempts"]))
            console.print(table)
