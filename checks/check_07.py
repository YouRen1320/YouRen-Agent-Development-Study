"""从仓库根目录运行 python checks/check_07.py，可追加题号 1、2 或 3。"""

import io
import runpy
import sys
from contextlib import redirect_stdout
from pathlib import Path

LESSON = Path(__file__).resolve().parents[1] / "lesson_07.py"


def require(condition, hint):
    if not condition:
        raise AssertionError(hint)


def output(method, *args):
    text = io.StringIO()
    with redirect_stdout(text):
        method(*args)
    return text.getvalue().strip()


def check_animal(ns):
    animal, dog = ns["Animal"], ns["Dog"]
    require(issubclass(dog, animal), "请让 Dog 继承 Animal。")
    require("eat" not in dog.__dict__, "Dog 中无需重复定义 eat，请使用继承的方法。")
    pet = dog()
    require(output(pet.eat) == "动物正在吃东西", "检查 Animal.eat() 打印的内容。")
    require(output(pet.bark) == "小狗正在叫", "检查 Dog.bark() 打印的内容。")


def check_student(ns):
    person, student = ns["Person"], ns["Student"]
    require(issubclass(student, person), "请让 Student 继承 Person。")
    require("introduce" in student.__dict__, "请在子类中重写 introduce()。")
    for name, age, sid in [("小明", 18, "2026001"), ("小红", 20, "0012")]:
        base = f"我叫{name}，今年{age}岁"
        require(person(name, age).introduce() == base, "请让 Person.introduce() 返回符合题意的字符串。")
        s = student(name, age, sid)
        require((s.name, s.age, s.student_id) == (name, age, sid), "姓名、年龄、学号应保存在同一对象中，保留学号前导零。")
        require(s.introduce() == f"{base}，学号是{sid}", "请复用父类返回的介绍，再拼上学号。")


def check_account(ns):
    account = ns["BankAccount"]("小明", 1000)
    require(getattr(account, "owner", None) == "小明", "请保存账户持有人 owner。")
    require(hasattr(account, "_BankAccount__balance"), "请检查 __balance 的双下划线。")
    require(account.get_balance() == 1000, "请通过 get_balance() 返回初始余额。")
    cases = [
        ("deposit", 500, 1500, "存款成功"),
        ("withdraw", 200, 1300, "取款成功"),
        ("withdraw", 2000, 1300, "余额不足，取款失败"),
        ("deposit", 0, 1300, None),
        ("deposit", -20, 1300, None),
        ("withdraw", 0, 1300, None),
        ("withdraw", -1, 1300, None),
        ("withdraw", 1300, 0, "取款成功"),
        ("withdraw", 1, 0, "余额不足，取款失败"),
    ]
    for action, amount, expected, message in cases:
        label = f"{action}({amount})"
        actual_message = output(getattr(account, action), amount)
        actual = account.get_balance()
        require(actual == expected, f"{label} 后余额应为 {expected}，实际为 {actual!r}。")
        if message is None:
            require(actual_message and "成功" not in actual_message, f"{label} 应提示金额无效。")
        else:
            require(message in actual_message, f"{label} 应输出“{message}”。")


def main():
    tests = {"1": check_animal, "2": check_student, "3": check_account}
    selected = sys.argv[1:] or list(tests)
    if any(i not in tests for i in selected):
        print("用法：python checks/check_07.py [1|2|3]")
        return 2
    try:
        with redirect_stdout(io.StringIO()):
            ns = runpy.run_path(str(LESSON))
    except SyntaxError as error:
        print(f"先检查 lesson_07.py 第 {error.lineno} 行。{error.msg}")
        return 1
    except Exception as error:
        print(f"请先单独运行 lesson_07.py 排查错误。{type(error).__name__}：{error}")
        return 1
    failed = 0
    for number in selected:
        try:
            with redirect_stdout(io.StringIO()):
                tests[number](ns)
        except AssertionError as error:
            failed += 1
            print(f"第 {number} 题 · 待完成　{error}")
        except Exception as error:
            failed += 1
            print(f"第 {number} 题 · 请检查　{type(error).__name__}：{error}")
        else:
            print(f"第 {number} 题 · 示例与自测通过")
    if not failed:
        print("已通过所选自测。请再核对代码写法，并记录实际进度。")
    return int(failed > 0)


if __name__ == "__main__":
    sys.exit(main())
