from data_loader import load_data
from quiz import Quiz


def show_menu():
    print("\n" + "=" * 40)
    print("       历史大事测验系统")
    print("=" * 40)
    print("1. 开始答题")
    print("2. 查看说明")
    print("3. 退出")
    print("=" * 40)


def show_help():
    print("\n📖 使用说明")
    print("本系统基于中国近现代史大事数据，提供两种题型：")
    print("  1. 问年份：根据事件描述回答发生年份")
    print("  2. 问事件：根据年份回答该年发生的大事")
    print("每道题答完立即显示对错，全部答完后显示得分和错题回顾。")
    input("\n按 Enter 键返回菜单...")


def main():
    data = load_data()
    quiz = Quiz(data)

    while True:
        show_menu()
        choice = input("请选择 (1-3): ").strip()

        if choice == "1":
            num_input = input("请输入题目数量 (默认10题): ").strip()
            try:
                num = int(num_input) if num_input else 10
                if num <= 0:
                    raise ValueError
            except ValueError:
                print("输入无效，使用默认值10题。")
                num = 10

            total_available = sum(len(e.events) for e in data)
            if num > total_available:
                print(f"题库仅有 {total_available} 道题，调整为 {total_available} 题。")
                num = total_available

            quiz.run(num_questions=num)

        elif choice == "2":
            show_help()

        elif choice == "3":
            print("再见！")
            break

        else:
            print("无效选择，请输入 1-3。")


if __name__ == "__main__":
    main()
