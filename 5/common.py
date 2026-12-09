def convert_button_to_function(button: str):
    button = button.removeprefix("[").removesuffix("]")
    if "->" in button:
        p1, p2 = button.split("->")
        return lambda x: x.replace(p1, p2)
    if "*" in button:
        value = int(button.removeprefix("*"))
        return lambda x: str(int(x) * value)
    if "/" in button:
        value = int(button.removeprefix("/"))
        return lambda x: str(int(x) // value)
    if button == "bksp":
        return lambda x: x[:-1] if len(x) > 1 else "0"
    if button == "oct":
        return lambda x: str(oct(int(x)))[2:]
    return lambda x: x + button if x != "0" else button
