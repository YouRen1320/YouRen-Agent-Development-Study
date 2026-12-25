messages = [
    {"role": "system", "content": "你是一名AI开发老师"},
    {"role": "user", "content": "什么是Python？"},
    {"role": "assistant", "content": "Python是一种编程语言"},
    {"role": "user", "content": "什么是Agent？"},
    {"role": "assistant", "content": "Agent是一种智能体"},
]

# 提取所有消息内容
contents = [message["content"] for message in messages]

# 只提取用户消息的内容
user_contents = [
    message["content"]
    for message in messages
    if message["role"] == "user"
]

# 提取所有角色，并自动去重
roles = {message["role"] for message in messages}

print("所有内容：", contents)
print("用户内容：", user_contents)
print("角色集合：", roles)

# 遍历聊天记录时，同时获取从 1 开始的编号
print("聊天记录：")
for index, message in enumerate(messages, start=1):
    print(f"{index}. {message['role']}：{message['content']}")

# 将两组数据按相同位置配对
models = ["GPT", "DeepSeek", "Qwen"]
providers = ["OpenAI", "DeepSeek", "阿里云"]

print("模型提供方：")
for model, provider in zip(models, providers):
    print(f"{model}：{provider}")
