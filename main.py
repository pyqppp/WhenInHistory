from data_loader import load_data
from quiz import Quiz
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()


def show_menu(total_questions: int = 0):
    menu_text = (
        f"[bold cyan]1. 开始答题[/]\n"
        f"[bold cyan]2. 查看说明[/]\n"
        f"[bold cyan]3. 退出[/]\n"
        f"[dim]题库共 {total_questions} 题[/]"
    )
    panel = Panel(menu_text, title="[bold yellow]历史大事测验系统[/]", width=40)
    console.print("\n", panel)


def show_help():
    console.print("\n[bold]📖 使用说明[/]")
    console.print("本系统基于中国近现代史大事数据，提供以下题型：")
    console.print("  - [bold]问年份[/]：根据事件描述回答发生年份")
    console.print("每道题答完立即显示对错，全部答完后显示得分和错题回顾。")
    Prompt.ask("\n按 Enter 键返回菜单", default="")


def main():
    data = load_data()
    quiz = Quiz(data)

    total_questions = sum(len(e.events) for e in data)

    while True:
        show_menu(total_questions)
        choice = Prompt.ask("请选择", choices=["1", "2", "3"], default="1")

        if choice == "1":
            num_input = Prompt.ask("请输入题目数量", default="10")
            try:
                num = int(num_input) if num_input else 10
                if num <= 0:
                    raise ValueError
            except ValueError:
                console.print("[red]输入无效，使用默认值10题。[/]")
                num = 10

            total_available = sum(len(e.events) for e in data)
            if num > total_available:
                console.print(
                    f"[yellow]题库仅有 {total_available} 道题，调整为 {total_available} 题。[/]"
                )
                num = total_available

            quiz.run(num_questions=num)

        elif choice == "2":
            show_help()

        elif choice == "3":
            console.print("[bold cyan]再见！[/]")
            break


if __name__ == "__main__":
    main()
