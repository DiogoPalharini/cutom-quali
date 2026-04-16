from src.custom_stack_class import CustomStack


def _is_allowed_number(value):
    if isinstance(value, bool):
        return False
    return isinstance(value, (int, float))


class NumberAscOrder:
    """Extrai valores de uma CustomStack por LIFO (pop) e devolve-os ordenados ascendente."""

    def sort(self, stack: CustomStack) -> list:
        if not isinstance(stack, CustomStack):
            raise TypeError("stack must be a CustomStack instance")

        extracted = []
        while not stack.is_empty():
            value = stack.pop()
            if not _is_allowed_number(value):
                raise ValueError("stack must contain only int or float values")
            extracted.append(value)

        return sorted(extracted)
