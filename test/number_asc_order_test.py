import random

import pytest

from src.custom_stack_class import CustomStack
from src.number_asc_order import NumberAscOrder


def test_sort_six_numbers_full_stack_represents_draw_order():
    stack = CustomStack(6)
    draw_order = [31, 7, 42, 5, 19, 12]
    for n in draw_order:
        stack.push(n)

    result = NumberAscOrder().sort(stack)

    assert result == sorted(draw_order)
    assert stack.is_empty() is True


def test_sort_empty_six_slot_stack_returns_empty_list():
    stack = CustomStack(6)
    result = NumberAscOrder().sort(stack)
    assert result == []
    assert stack.is_empty() is True


def test_sort_rejects_non_custom_stack():
    with pytest.raises(TypeError, match="CustomStack"):
        NumberAscOrder().sort([])


def test_sort_rejects_non_numeric_element():
    stack = CustomStack(2)
    stack.push(1)
    stack.push("x")
    with pytest.raises(ValueError, match="int or float"):
        NumberAscOrder().sort(stack)


def test_sort_rejects_bool_as_element():
    stack = CustomStack(2)
    stack.push(True)
    with pytest.raises(ValueError):
        NumberAscOrder().sort(stack)


def test_sort_with_mocked_random_draws(mocker):
    mocker.patch("random.randint", side_effect=[9, 3, 7, 1, 5, 2])

    stack = CustomStack(6)
    for _ in range(6):
        stack.push(random.randint(1, 49))

    result = NumberAscOrder().sort(stack)

    assert result == [1, 2, 3, 5, 7, 9]
