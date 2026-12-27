import features
import chat
import history


def show_main_menu():
    print("\n===== 灵枢综合系统 =====")
    print("1 灵枢聊天（最多5轮有效对话）")
    print("2 灵枢算力站（四则运算与幂）")
    print("3 题型分析助手")
    print("4 登录判断")
    print("5 猜数字游戏")
    print("6 查看全部历史记录")
    print("7 清空全部历史记录")
    print("0 退出程序")


def main():
    while True:
        show_main_menu()
        choice = input("请选择：").strip()

        if choice == "1":
            chat.start_chat(max_round=5)

        elif choice == "2":
            features.run_calculator()

        elif choice == "3":
            features.run_analysis()

        elif choice == "4":
            features.run_login()

        elif choice == "5":
            features.run_guess_number()

        elif choice == "6":
            records = history.get_all_records()
            if not records:
                print("暂无记录")
            else:
                for item in records:
                    print(item)

        elif choice == "7":
            history.clear_all()
            print("历史已清空")

        elif choice == "0":
            print("已退出，再见")
            break

        else:
            print("输入有误，请重新选择")


if __name__ == "__main__":
    main()