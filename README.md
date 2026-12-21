# AI 应用开发学习记录

从 Python 基础开始，每天用约一小时写代码、运行和复盘，最终独立开发、测试和部署企业智能知识库与业务助手。

**[继续上次的练习](PROGRESS.md)**　·　[六阶段学习路线](notes/00-学习路线.md)　·　[换电脑与同步](notes/sync.md)

## 怎样使用这个仓库

1. 打开 [学习进度](PROGRESS.md)，从「下次先做」进入题目和代码。按课复习时，同一张表里也有笔记、作业和测试记录。
2. 在 PyCharm 打开整个仓库，选择本机的 Python 解释器。第 1～7 课只用标准库。第 5 课从 [main.py](lesson_05/main.py) 运行，其他课直接运行对应的 `lesson_XX.py`。
3. 结束时把实际输出、没解决的问题和下一步写进 [PROGRESS.md](PROGRESS.md)，和练习一起提交。新课笔记可以复制 [笔记模板](notes/template.md)。

### 第 7 课练习与自测

[第 1 题 · 动物继承](notes/07-继承与封装.md#作业-1-动物继承)　·　[第 2 题 · 学生自我介绍](notes/07-继承与封装.md#作业-2-学生自我介绍)　·　[第 3 题 · 银行账户封装](notes/07-继承与封装.md#作业-3-银行账户封装)

在 [lesson_07.py](lesson_07.py) 中一次完成一题，取消该题下方试运行代码的注释。在仓库根目录运行以下命令。Windows 可把 `python3` 换成 `py`，已激活虚拟环境时可用 `python`。

```bash
python3 lesson_07.py
python3 checks/check_07.py 1
```

初始模板直接运行没有输出，自测会显示「待完成」。把末尾的 `1` 换成 `2` 或 `3` 可以检查其他题，省略题号会检查全部三题。

### FastAPI 入门示例（可选）

复习 [hello_api.py](hello_api.py) 时，使用 Python 3.12 或 3.13 的虚拟环境。激活后在仓库根目录安装 [示例依赖](requirements-api.txt) 并启动服务。

```bash
python -m pip install -r requirements-api.txt
python -m uvicorn hello_api:app --reload
```

打开 [本地接口文档](http://127.0.0.1:8000/docs)，试试 `GET /hello` 和 `POST /echo`。后者接收 `{"text": "你好"}` 并返回相同内容。

## 学习路线

[学习路线与项目目标](notes/00-学习路线.md) 列出了各阶段的建议用时和自测任务。下面按阶段列出知识点。

### 1. Python 与后端基础

-   Python 工程基础、异步编程
-   FastAPI、Pydantic
-   HTTP、数据库、Git

### 2. 大模型应用基础

-   大模型 API 调用
-   Prompt Engineering
-   多轮对话、Streaming
-   Token、上下文窗口
-   Structured Output、Function Calling

### 3. RAG 知识库开发

-   文档解析与文本切分
-   Embedding、向量检索
-   向量数据库（先学 Qdrant）
-   混合检索、Reranker
-   RAG 效果评估与优化

### 4. Agent 智能体开发

-   Agent 基本原理
-   Tool Calling
-   LangChain
-   LangGraph
-   Memory、状态管理与工作流
-   多工具协作

### 5. 企业级 AI 应用开发

-   RAG + Agent 综合应用
-   Python 与 Java / Spring Boot 集成
-   MySQL、Redis
-   用户认证、权限与数据隔离
-   Docker、Linux、部署

### 6. AI 应用评估与优化

-   RAG 检索与回答质量评估
-   Agent 工具调用评估
-   日志、追踪与异常处理
-   模型选择、成本和性能优化
-   模型微调基础（按需学习）

## 底层知识：按需补充

不把机器学习、深度学习和传统 NLP 作为开始 RAG / Agent
的前置门槛。在项目中遇到相关问题时，再针对性学习：

-   **机器学习：** 训练与测试、过拟合、Precision、Recall、F1
-   **深度学习：** 神经网络、梯度、损失函数基本概念
-   **NLP：** Token、Embedding、文本相似度
-   **Transformer：** Attention 和整体架构

暂时不必深入复杂数学推导、从零训练模型或实现 Transformer。

## 最终实战项目

**企业智能知识库与业务助手**

-   支持文档上传、解析、向量化和知识库问答
-   回答展示资料来源，缺少依据时能够说明
-   Agent 能调用知识库和业务 API
-   支持用户权限与数据隔离
-   提供测试、日志和效果评估
-   使用 Docker 部署

## 学习原则

1.  先做出可运行的功能，再逐步优化。
2.  每次推进一个小功能，完成后运行和测试。
3.  AI Coding 负责提高开发效率，自己要理解关键逻辑。
4.  不为了使用框架而过度封装。
5.  遇到问题再补充机器学习、深度学习和 NLP 知识。
6.  以独立完成需求分析、开发、测试和部署作为学习目标。

**最终方向：能调用模型 → 能构建 RAG → 能开发 Agent → 能集成企业业务 →
能评估、优化和部署 AI 应用。**
