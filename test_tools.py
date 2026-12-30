"""运行 python test_tools.py，检查工具函数是否按要求返回结果。"""

from tools import say_hello, add, subtract, multiply, divide


def check(name, actual, expected):
    if actual != expected:
        raise AssertionError(f"{name} 未通过：期望 {expected!r}，实际 {actual!r}")


check("问候语非空", len(say_hello()) > 0, True)
check("2 + 3", add(2, 3), 5)
check("7 + (-10)", add(7, -10), -3)
check("0 + 0", add(0, 0), 0)
check("10 - 4", subtract(10, 4), 6)
check("3 - 8", subtract(3, 8), -5)
check("6 × 7", multiply(6, 7), 42)
check("(-3) × 4", multiply(-3, 4), -12)
check("0 × 99", multiply(0, 99), 0)
check("8 ÷ 2", divide(8, 2), 4)
check("7 ÷ 2", divide(7, 2), 3.5)
check("(-9) ÷ 3", divide(-9, 3), -3)
check("1 ÷ 3 保留六位小数", divide(1, 3), 0.333333)
check("0 ÷ 5", divide(0, 5), 0)
check("8 ÷ 0 返回空值", divide(8, 0), None)

print("工具函数检查全部通过，共 15 项。")
