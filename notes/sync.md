# 在另一台电脑上继续学习

**只维护一份进度。** 在仓库根目录的 [PROGRESS.md](../PROGRESS.md) 中更新「当前进度」和「下次先做」。每课笔记保存知识点、易错点和运行结果，Python 文件保留自己的练习。换电脑前确保已经把本地提交推送到 GitHub。

## 第一次在新电脑学习

先准备 Git 和 Python，推荐 Python 3.12 或 3.13。下文以 macOS 为例，Windows 可把 `python3` 换成 `py`，已激活虚拟环境时可用 `python`。下面的克隆命令适合配好 GitHub SSH 的电脑，也可以用 [仓库页面](https://github.com/YouRen1320/YouRen-Agent-Development-Study) 提供的 HTTPS 地址。

```bash
git clone git@github.com:YouRen1320/YouRen-Agent-Development-Study.git
cd YouRen-Agent-Development-Study
git remote -v
python3 --version
python3 lesson_06.py
```

1. 在 PyCharm 中打开整个仓库目录，选择这台电脑可用的 Python 解释器。前七课的练习只用标准库。要运行 FastAPI 时再按 [README](../README.md) 安装依赖。
2. 如使用 Obsidian，可把同一仓库目录作为本地库打开。只用编辑器也可以读写 Markdown。
3. 打开 `PROGRESS.md`，从“下次先做”进入对应代码。需要 AI 接着教时，使用其中的续学说明。
4. 新电脑需要单独配置 Git 提交身份和 GitHub 写入权限。提交前用 `git config user.name` 和 `git config user.email` 核对署名和邮箱。

## 这台电脑已经克隆过

> **旧副本首次更新**　仓库从 2026-12-22 起停止跟踪 `.idea/` 和 `.obsidian/`。另一台电脑拉取这次变更时，Git 可能会删除之前跟踪的配置文件。如需保留，请先关闭相关应用，把这两个目录复制到仓库外，更新后按需放回。

先在仓库根目录看 `git status`。如果有未提交的修改，先妥善保存，再拉取。

```bash
git status
git pull --ff-only
```

若提示分支已分叉，保留两边改动，先检查提交历史再合并。避免用强制推送覆盖另一台电脑上的学习记录。

## 每次离开电脑前

先运行本次练习，再更新进度。就算只做了一半，也写明最后一个通过的例子和下次要改的地方。下面以第 7 课第一题为例，按实际改动选择文件和提交说明。

```bash
python3 lesson_07.py
python3 checks/check_07.py 1
git status --short
git add PROGRESS.md lesson_07.py "notes/07-继承与封装.md"
git diff --cached
git commit -m "第7课：完成动物继承，下一步练习学生自我介绍"
git push
git status -sb
```

核对 `git diff --cached` 的内容之后再提交。如果还没做完，改用符合进度的提交信息。推送成功后确认远端能看到这次提交，再换电脑。仅执行 `git commit` 会把记录留在当前电脑。

## 如何使用第 7 课自测

练习文件初始保留 `pass` 和注释，直接运行不会有输出。每写完一题取消该题的试运行注释。在仓库根目录运行 `python3 checks/check_07.py 1` 可单独检查第一题，把参数换成 2 或 3 可检查对应题目。省略数字会依次检查三题。

自测会执行自己写的 `lesson_07.py`，检查部分行为。初始模板显示“待完成”属于预期。检查通过后，仍需查看源代码是否按题意复用 `super()` 和封装属性。它不会自动改动进度表或代替课后测试。

## 公开仓库与个人配置

- 保留例子、作业、笔记和依赖说明。API 密钥、真实账号密码、含个人信息的聊天记录和内部业务文档都留在本地。示例中使用虚构数据。
- [忽略规则](../.gitignore) 将 `.venv/`、`__pycache__/`、`.env`、`.idea/` 和 `.obsidian/` 留在本机。换电脑后重新创建环境即可。
- 如果真实密钥已推送，尽快在对应服务撤销并更换。仅删除本地文件无法清除历史提交。

## 新增一课

复制 `notes/template.md`，按课号和主题命名。把笔记和代码的相对链接写入进度表，学完后补上实际结果。尽量每次只在一台电脑上编辑，减少合并冲突。

参考资料包括 [Git 克隆](https://git-scm.com/docs/git-clone)、[Git 拉取](https://git-scm.com/docs/git-pull)、[Git 推送](https://git-scm.com/docs/git-push) 和 [忽略文件规则](https://git-scm.com/docs/gitignore)。
