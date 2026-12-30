from tools import say_hello, add, subtract, multiply, divide

# 只保存本次运行中的成功对话，程序关闭后不会写入文件。
history = []

GREETINGS = ("你好", "嗨", "哈喽", "早上好", "下午好", "晚上好")

print("灵枢 Nexus 已启动。输入「帮助」查看可用指令。")

while True:
    try:
        cmd = input("指令> ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\n输入结束，已退出。")
        break

    if cmd == "退出":
        print(f"再见！本次共记录了 {len(history)} 条对话。")
        break

    if cmd in ("帮助", "菜单"):
        print("可用指令：你好、加法、减法、乘法、除法、历史、帮助、退出")
        print("做算术时，先输入指令，再按提示输入两个整数。")
        continue

    if cmd == "历史":
        if len(history) == 0:
            print("暂无记录。")
        else:
            print("本次会话的记录：")
            for i, item in enumerate(history, 1):
                print(f"{i}. {item}")
        continue

    if cmd in GREETINGS:
        reply = say_hello()
    elif cmd in ("加法", "减法", "乘法", "除法"):
        try:
            a = int(input("数字 A> "))
            b = int(input("数字 B> "))
        except ValueError:
            print("输入有误：两个数都必须是整数，请重新选择指令。")
            continue

        if cmd == "加法":
            result = add(a, b)
            reply = f"{a} + {b} = {result}"
        elif cmd == "减法":
            result = subtract(a, b)
            reply = f"{a} - {b} = {result}"
        elif cmd == "乘法":
            result = multiply(a, b)
            reply = f"{a} × {b} = {result}"
        else:
            result = divide(a, b)
            if result is None:
                print("除数不能为 0，请换一个数再试。")
                continue
            reply = f"{a} ÷ {b} = {result}"
    elif cmd == "你是谁":
        reply = "我是灵枢 Nexus，一个用 Python 写的小助手。"
    elif cmd == "谢谢":
        reply = "不客气！能帮到你我很开心。"
    else:
        print("我还没学会这句话。输入「帮助」查看可用指令。")
        continue

    print(reply)
    if cmd in GREETINGS:
        history.append(f"你：{cmd} → 灵枢：{reply}")
    elif cmd in ("加法", "减法", "乘法", "除法"):
        history.append(f"你：{cmd} {a} {b} → 灵枢：{reply}")
    else:
        history.append(f"你：{cmd} → 灵枢：{reply}")
