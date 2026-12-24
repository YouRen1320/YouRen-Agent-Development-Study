message = [{"role": "system", "content": "你是一名AI开发老师"},
           {"role": "user", "content": "什么是Python?"},
           {"role": "assistant", "content": "Python是一种编程语言"}]


def add_message(role: str, content: str):
    message.append({"role": role, "content": content})


add_message("user", "什么是Agent？")
add_message("assistant", "Agent是能够感知环境并执行任务的智能体")
print("---------------------------------")


def show_messages():
    for value in message:
        print(f"{value["role"]}：{value["content"]}")


show_messages()
print("---------------------------------")


def count_message() -> int:
    return len(message)


print(count_message())
print("---------------------------------")


def get_last_message() -> str:
    if len(message) == 0:
        return "暂无消息"
    return message[-1]["content"]


print(get_last_message())
print("---------------------------------")

def set_message()->list:
    messages=set()
    for value in message:
        messages.add(value["role"])
    return messages

print(set_message())