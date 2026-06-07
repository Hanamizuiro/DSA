from stack import Stack


def is_balanced(input_str: str) -> bool:
    stack = Stack()

    for char in input_str:
        if char == "(":
            stack.push(char)
        elif char == ")":
            top_item = stack.pop()
            if top_item is None:
                return False
    return stack.size() == 0 
