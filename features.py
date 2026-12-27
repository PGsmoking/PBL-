import random
import history
admin_name = "我是神枪手"
admin_pwd = "100"

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "除数不能为 0"
    return a / b


def power(a, b):
    return a ** b

def login(username, password):
    if username == "" or password == "":
        return "账号和密码不能为空。"

    if username == admin_name and password == admin_pwd:
        return "登录成功，欢迎回来！"

    if username != admin_name:
        return "账号不存在。"

    return "密码错误，请重新输入。"


def run_login():
    username = input("请输入账号：").strip()
    password = input("请输入密码：").strip()
    result = login(username, password)
    print(result)
    history.record_function(f"登录判断：{username} -> {result}")
    return result



def analyze_score(score):
    if score > 100 or score < 0:
        return "非法分数"
    elif 90 <= score <= 100:
        return "优秀"
    elif 80 <= score < 90:
        return "良好"
    elif 70 <= score < 80:
        return "中等"
    elif 60 <= score < 70:
        return "及格"
    else:
        return "不及格"


def analyze_height(height):
    if height > 190:
        return "超高"
    elif 180 < height <= 190:
        return "高个子"
    elif 170 < height <= 180:
        return "中等身高"
    elif 160 < height <= 170:
        return "偏矮"
    else:
        return "矮小"


def analyze_age(age):
    if age > 18:
        return "成年了"
    else:
        return "未成年"


def analyze_name(name):
    if name == "小明":
        return "欢迎小明"
    else:
        return "欢迎陌生人"


def compare_numbers(a, b):
    if a > b:
        return "a更大"
    else:
        return "b更大或者相等"


def is_even(n):
    if n % 2 == 0:
        return "偶数"
    else:
        return "奇数"


def check_guess(guess, target):
    if guess > target:
        return "猜大了！"
    elif guess < target:
        return "猜小了！"
    else:
        return "猜对了！"


def run_guess_number():
    target = random.randint(1, 100)
    count = 0
    print("我想好了一个 1~100 的数字，来猜猜看吧！（输入 q 退出游戏）")

    while True:
        user_input = input("请输入你猜的数字：").strip()

        if user_input.lower() == "q":
            msg = f"游戏结束，答案是 {target}。"
            print(msg)
            history.record_function(f"猜数字退出：答案 {target}")
            return

        if user_input == "":
            print("不要输入空白内容，请重新输入！")
            continue

        try:
            guess = int(user_input)
        except ValueError:
            print("请输入整数哦。")
            continue

        count += 1
        result = check_guess(guess, target)
        print(result)

        if guess == target:
            msg = f"恭喜你猜对了！答案就是 {target}，你一共猜了 {count} 次。"
            print(msg)
            history.record_function(f"猜数字：答案 {target}，猜了 {count} 次")
            break



def get_mock_weather(city="北京"):
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    temp = random.randint(-5, 35)
    return f"{city}：{month}月{day}日{temp}摄氏度"



def solve_simple_arithmetic(text):
    clean = text.replace("？", "").replace("?", "").replace("＝", "=").replace("=", "").strip()
    for op_symbol, func, op_show in [
        ("+", add, "+"),
        ("-", subtract, "-"),
        ("*", multiply, "*"),
        ("/", divide, "/"),
    ]:
        if op_symbol in clean:
            parts = clean.split(op_symbol)
            if len(parts) == 2:
                left, right = parts[0].strip(), parts[1].strip()
                try:
                    a = int(left)
                    b = int(right)
                except ValueError:
                    try:
                        a = float(left)
                        b = float(right)
                    except ValueError:
                        return None
                res = func(a, b)
                return f"{a} {op_show} {b} = {res}"
    return None


def run_calculator():
    while True:
        print("===== 灵枢算力站 2.0 =====")
        print("1 加 2 减 3 乘 4 除 5 幂")
        print("6 查看历史 7 清空历史 0 退出")
        choice = input("请选择：").strip()

        if choice not in ("0", "1", "2", "3", "4", "5", "6", "7"):
            print("输入有误，请重新选择")
            continue

        if choice in ("1", "2", "3", "4", "5"):
            try:
                a = int(input("第一个数："))
                b = int(input("第二个数："))
            except ValueError:
                print("输入有误，请输入整数")
                continue

            if choice == "1":
                symbol, result = "+", add(a, b)
            elif choice == "2":
                symbol, result = "-", subtract(a, b)
            elif choice == "3":
                symbol, result = "*", multiply(a, b)
            elif choice == "4":
                symbol, result = "/", divide(a, b)
            else:
                symbol, result = "**", power(a, b)

            line = f"{a} {symbol} {b} = {result}"
            print(line)
            history.record_function(line)

        elif choice == "6":
            records = history.get_func_records()
            if not records:
                print("暂无记录")
            else:
                print("--- 计算历史 ---")
                for item in records:
                    print(item)

        elif choice == "7":
            history.clear_func()
            print("历史已清空")

        elif choice == "0":
            print("已退出，再见")
            break



def run_analysis():
    while True:
        print("\n===== 题型分析助手 =====")
        print("1 分数等级 2 身高等级 3 年龄判断")
        print("4 姓名欢迎 5 两数比较 6 奇偶判断")
        print("0 返回主菜单")
        choice = input("请选择：").strip()

        if choice == "0":
            break

        elif choice == "1":
            try:
                score = int(input("请输入分数：").strip())
            except ValueError:
                print("请输入整数")
                continue
            res = analyze_score(score)
            print(res)
            history.record_function(f"分数分析 {score} -> {res}")

        elif choice == "2":
            try:
                height = float(input("请输入身高(cm)：").strip())
            except ValueError:
                print("请输入数字")
                continue
            res = analyze_height(height)
            print(res)
            history.record_function(f"身高分析 {height} -> {res}")

        elif choice == "3":
            try:
                age = int(input("请输入年龄：").strip())
            except ValueError:
                print("请输入整数")
                continue
            res = analyze_age(age)
            print(res)
            history.record_function(f"年龄分析 {age} -> {res}")

        elif choice == "4":
            name = input("请输入名字：").strip()
            res = analyze_name(name)
            print(res)
            history.record_function(f"姓名分析 {name} -> {res}")

        elif choice == "5":
            try:
                a = int(input("请输入整数 a：").strip())
                b = int(input("请输入整数 b：").strip())
            except ValueError:
                print("请输入整数")
                continue
            res = compare_numbers(a, b)
            print(res)
            history.record_function(f"比较 {a} 和 {b} -> {res}")

        elif choice == "6":
            try:
                n = int(input("请输入数字：").strip())
            except ValueError:
                print("请输入整数")
                continue
            res = is_even(n)
            print(res)
            history.record_function(f"奇偶判断 {n} -> {res}")

        else:
            print("输入有误，请重新选择")