"""一个适合新手阅读的命令行计算器。"""


def calculate(a, b, operator):
    """根据运算符计算两个数。"""
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator == "/":
        if b == 0:
            raise ZeroDivisionError("除数不能为 0")
        return a / b
    raise ValueError(f"不支持的运算符：{operator}")


def read_number(prompt):
    """反复提示，直到用户输入合法数字。"""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("输入无效，请输入一个数字，例如 3、-1.5 或 0.25。")


def format_result(value):
    """整数结果不显示多余的 .0。"""
    if float(value).is_integer():
        return str(int(value))
    return str(value)


def main():
    print("简单计算器（输入 q 退出）")

    while True:
        operator = input("\n请输入运算符（+、-、*、/），或输入 q 退出：").strip()

        if operator.lower() == "q":
            print("再见！")
            break

        if operator not in {"+", "-", "*", "/"}:
            print("运算符无效，请使用 +、-、*、/。")
            continue

        a = read_number("请输入第一个数：")
        b = read_number("请输入第二个数：")

        try:
            result = calculate(a, b, operator)
        except ZeroDivisionError as error:
            print(f"计算失败：{error}")
        else:
            print(f"结果：{format_result(result)}")


if __name__ == "__main__":
    main()
