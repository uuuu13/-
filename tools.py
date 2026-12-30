"""灵枢 Nexus 的小工具：问候语和四则运算。"""


def say_hello():
    return "你好呀！我是灵枢 Nexus，很高兴认识你。"


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    result = a / b
    if result == int(result):
        return int(result)
    return round(result, 6)
