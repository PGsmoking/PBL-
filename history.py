chat_records = []
func_records = []


def record_chat(user_say, bot_reply):
    chat_records.append(f"用户：{user_say}")
    chat_records.append(f"灵枢：{bot_reply}")


def record_system_chat(message):
    chat_records.append(f"灵枢：{message}")


def record_function(record_str):
    func_records.append(record_str)


def get_chat_records():
    return chat_records


def get_func_records():
    return func_records


def get_all_records():
    all_list = []
    if chat_records:
        all_list.append("--- 聊天记录 ---")
        all_list.extend(chat_records)
    if func_records:
        all_list.append("--- 功能/计算历史 ---")
        all_list.extend(func_records)
    return all_list


def clear_chat():
    chat_records.clear()


def clear_func():
    func_records.clear()


def clear_all():
    chat_records.clear()
    func_records.clear()