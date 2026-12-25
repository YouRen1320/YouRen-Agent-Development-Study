import json
from pathlib import Path
from datetime import datetime

# 需求一：管理文件路径
BASE_DIR = Path(__file__).resolve().parent
data = BASE_DIR / "data"
data.mkdir(exist_ok=True)

message = data / "messages.json"


# 需求二：读取历史消息
def load_messages() -> list[dict[str, str]]:
    try:
        content = message.read_text(encoding="utf-8")
        result = json.loads(content)

        if not isinstance(result, list):
            raise TypeError("JSON数据必须是列表")

        for item in result:
            if not isinstance(item, dict):
                raise TypeError("聊天记录中的每一项必须是字典")

            if not all(isinstance(item.get(key), str)
                       for key in ("role", "content")):
                raise TypeError("聊天记录必须包含字符串类型的role和content")

        return result

    except FileNotFoundError:
        return []

    except json.JSONDecodeError as e:
        raise ValueError(f"JSON格式错误：{e}") from e


# 需求三：保存聊天记录
def save_message(messages: list[dict[str, str]]) -> None:
    with message.open("w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=4)


# 需求四：添加聊天消息
def add_message(
        messages: list[dict[str, str]],
        role: str,
        content: str
) -> None:
    new_message = {
        "role": role,
        "content": content,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    messages.append(new_message)
    save_message(messages)


# 需求五：显示聊天记录
def show_messages(messages: list[dict[str, str]]) -> None:
    if not messages:
        print("暂无聊天记录")
        return

    result = [
        f"{item['role']}：{item['content']}"
        for item in messages
    ]

    print("\n".join(result))


# 主程序：统一在最后执行
if __name__ == "__main__":
    messages = load_messages()

    add_message(messages, "user", "你好")
    add_message(messages, "assistant", "你好！有什么可以帮你？")

    show_messages(messages)
