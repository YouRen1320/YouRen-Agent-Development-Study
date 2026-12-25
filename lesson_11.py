"""第 11 课：HTTP 请求与响应示例。

使用 Python 标准库 urllib，避免额外安装依赖。
"""

import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen


url = "https://jsonplaceholder.typicode.com/todos/1"

# 创建一个 GET 请求，并声明希望接收 JSON 数据
request = Request(
    url,
    method="GET",
    headers={"Accept": "application/json"},
)

print("请求方法：", request.method)
print("请求地址：", request.full_url)
print("请求头：", dict(request.header_items()))

try:
    # urlopen 发送请求，并返回响应对象
    with urlopen(request, timeout=10) as response:
        body = response.read().decode("utf-8")
        data = json.loads(body)

        print("状态码：", response.status)
        print("响应类型：", response.headers.get("Content-Type"))
        print("响应数据：", data)
        print("标题：", data["title"])

except Exception as error:
    print("请求失败：", type(error).__name__, error)


# POST 请求示例：向服务器发送 JSON 数据
post_url = "https://jsonplaceholder.typicode.com/posts"
post_data = {
    "role": "user",
    "content": "什么是Python？",
}
post_body = json.dumps(post_data, ensure_ascii=False).encode("utf-8")

post_request = Request(
    post_url,
    data=post_body,
    method="POST",
    headers={
        "Accept": "application/json",
        "Content-Type": "application/json; charset=utf-8",
    },
)

try:
    with urlopen(post_request, timeout=10) as response:
        response_body = response.read().decode("utf-8")
        created_data = json.loads(response_body)

        print("POST 状态码：", response.status)
        print("服务器收到的内容：", created_data)

except Exception as error:
    print("POST 请求失败：", type(error).__name__, error)


# 路径参数示例：1 是 URL 路径中的资源编号
path_parameter_url = "https://jsonplaceholder.typicode.com/todos/1"

with urlopen(path_parameter_url, timeout=10) as response:
    path_data = json.loads(response.read().decode("utf-8"))

print("路径参数 URL：", path_parameter_url)
print("路径参数结果：", path_data)


# 查询参数示例：postId=1 是 URL ? 后面的筛选条件
query_parameters = {"postId": 1}
query_string = urlencode(query_parameters)
query_parameter_url = (
    f"https://jsonplaceholder.typicode.com/comments?{query_string}"
)

with urlopen(query_parameter_url, timeout=10) as response:
    comments = json.loads(response.read().decode("utf-8"))

print("查询参数 URL：", query_parameter_url)
print("符合条件的评论数量：", len(comments))
print("第一条评论：", comments[0])
