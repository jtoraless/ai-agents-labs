from typing import Callable

class Tool: 

    def __init__(
        self,
        name: str,
        description: str,
        func: Callable,
        arguments: list,
        outputs: str
    ):
        self.name = name
        self.description = description
        self.func = func
        self.arguments = arguments
        self.outputs = outputs

    def to_string(self) -> str:
        args_str = ", ".join([
            f"{arg_name}: {arg_type}"
            for arg_name, arg_type in self.arguments
        ])

        return (
            f"Tool Name: {self.name},"
            f" Description: {self.description},"
            f" Arguments: {args_str},"
            f" outputs: {self.outputs}"
        )

    def __call__(self, *args, **kwargs):
        return self.func(*args, **kwargs)




def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b


if __name__ == "__main__":

    calculator_tool = Tool(
        name="calculator",
        description="Multiply two integers.",
        func=multiply,
        arguments=[("a", "int"), ("b", "int")],
        outputs="int"
    )
    
    assert calculator_tool(10, 4) == 40
    assert calculator_tool(a=7, b=8) == 56
    assert calculator_tool(2, b=9) == 18

    print("All tests passed.")
