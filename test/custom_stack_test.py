import pytest

from src.custom_stack_class import (
    CustomStack,
    StackEmptyException,
    StackFullException,
)


@pytest.fixture
def empty_stack():
    return CustomStack(3)


def test_push_one_element_in_stack():
    element_value = 5.0
    cut = CustomStack(5)
    cut.push(element_value)
    assert cut.is_empty() is False
    assert cut.top() == element_value
    assert cut.size() == 1


def test_new_stack_is_empty_and_zero_size(empty_stack):
    assert empty_stack.is_empty() is True
    assert empty_stack.size() == 0


def test_pop_on_empty_raises(empty_stack):
    with pytest.raises(StackEmptyException):
        empty_stack.pop()


def test_top_on_empty_raises(empty_stack):
    with pytest.raises(StackEmptyException):
        empty_stack.top()


def test_push_until_full_then_push_raises():
    cut = CustomStack(2)
    cut.push(1)
    cut.push(2)
    assert cut.size() == 2
    with pytest.raises(StackFullException):
        cut.push(3)


def test_pop_returns_lifo_order(empty_stack):
    empty_stack.push("a")
    empty_stack.push("b")
    assert empty_stack.pop() == "b"
    assert empty_stack.pop() == "a"
    assert empty_stack.is_empty() is True


def test_top_does_not_remove_element(empty_stack):
    empty_stack.push(10)
    assert empty_stack.top() == 10
    assert empty_stack.top() == 10
    assert empty_stack.size() == 1


def test_size_tracks_pushes_and_pops(empty_stack):
    assert empty_stack.size() == 0
    empty_stack.push(1)
    assert empty_stack.size() == 1
    empty_stack.push(2)
    assert empty_stack.size() == 2
    empty_stack.pop()
    assert empty_stack.size() == 1
