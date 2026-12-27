import features
import history


def reply(question):
    q = question.strip()

    arithmetic = features.solve_simple_arithmetic(q)
    if arithmetic is not None:
        return arithmetic

    if "你好" in q:
        return "你好呀，我是灵枢，很高兴见到你！"
    elif "你是谁" in q or "名字" in q:
        return "我叫灵枢，是你的编程小助手。"
    elif "时间" in q:
        return "现在我还不会读取系统时间哦"
    elif "天气" in q:
        if "日期" in q or "多少" in q or "度" in q or "北京" in q:
            return features.get_mock_weather("北京")
        return "今天晴转多云，适合写代码。"
    elif "笑话" in q:
        return "程序员最怕的bug，是前任发来的“在吗”。"
    elif "谁做的" in q:
        return "我是 PBL 小组同学一起做出来的。"
    else:
        return "抱歉，我暂时理解不了这句话"


def start_chat(max_round=5):

    current_round = 0
    count = 0

    print(f"灵枢已启动，最多可以对话{max_round}轮，输入再见退出")

    while True:
        say = input("你说什么？")
        clean_say = say.strip()

        if clean_say == "再见":
            bot_reply = "下次见！"
            print(bot_reply)
            history.record_chat(say, bot_reply)
            break

        if clean_say == "":
            bot_reply = "不要输入空白内容，请重新说点什么吧！"
            print(bot_reply)
            history.record_chat(say, bot_reply)
            continue


        current_round += 1

        if "统计" in clean_say:
            bot_reply = f"你一共说了{count}句话"
            print(bot_reply)
            count += 1
            history.record_chat(say, bot_reply)

        elif "历史" in clean_say:
            print("--- 聊天记录 ---")
            records = history.get_chat_records()
            if records:
                for item in records:
                    print(item)
            else:
                print("暂无记录")
            bot_reply = "已为你展示聊天记录"
            count += 1
            history.record_chat(say, bot_reply)

        elif "猜数字" in clean_say:
            features.run_guess_number()
            bot_reply = "猜数字游戏结束"
            count += 1
            history.record_chat(say, bot_reply)

        else:
            bot_reply = reply(clean_say)
            print(bot_reply)
            count += 1
            history.record_chat(say, bot_reply)

        if current_round >= max_round:
            end_msg = "已经到达最大对话轮数，本次聊天结束！"
            print(end_msg)
            history.record_system_chat(end_msg)
            break