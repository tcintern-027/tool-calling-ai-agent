from langchain_core.tools import tool


@tool
def calculator(expression: str) -> str:
    """
    Calculate a mathematical expression.

    Use this tool when the user asks for arithmetic or mathematical
    calculations.
    """
    try:
        allowed_characters = "0123456789+-*/(). %"

        if not all(character in allowed_characters for character in expression):
            return "Error: Invalid characters in mathematical expression."

        result = eval(expression, {"__builtins__": {}}, {})

        return str(result)

    except Exception as exc:
        return f"Calculator error: {exc}"