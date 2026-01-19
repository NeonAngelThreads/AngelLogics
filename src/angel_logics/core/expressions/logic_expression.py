from src.angel_logics.core.abstracts import AbstractEvaluable
from src.angel_logics.core.expressions.components.logic_operators import Operator


class AtomicVariable(AbstractEvaluable):
    value = True
    name = ""

    def __init__(self, name: str, value: bool = True, negation: bool = True) -> None:
        self.name = name
        self.value = value
        self.negation = negation

    def __eq__(self, other: any) -> bool:
        return str(other) == self.name

    def __str__(self) -> str:
        prefix = "" if self.negation else "-"
        return prefix + self.name

    @staticmethod
    def from_text(string: str) -> "AtomicVariable":
        neg: bool = not string.startswith("-")
        return AtomicVariable(string.replace("-", "", 1), negation=neg)

    def evaluate(self, trues_input: list) -> bool:
        if self not in trues_input:
            return True
        if self.negation:
            return self.value
        else:
            return not self.value


class LinkedExpression(AbstractEvaluable):
    next_condition = None
    expression = None
    operator: Operator = None

    def __init__(self, expression=None, operator=None, next_condition=None) -> None:
        self.expression = expression
        self.operator = operator
        self.next_condition = next_condition

    def __str__(self):
        result = ""
        node = self
        while node.next_condition is not None:
            # if isinstance(node.expression, AtomicVariable):
            result += str(node.expression) + " " + node.operator.name + " "
            node = node.next_condition
        result += str(node.expression)
        neg = "-" if not self.negation else ""

        return neg + "(" + result + ")"

    def set_negation(self, neg: bool) -> "LinkedExpression":
        self.negation = neg
        return self

    def evaluate(self, trues_input: list) -> bool:
        result: bool = None

        node = self
        while node is not None:
            if node.expression is None:
                continue

            new_result = node.expression.evaluate(trues_input)
            if result is None:
                result = new_result

            if self.operator == Operator.IMPLIES:
                result = not result or new_result

            elif self.operator == Operator.OR:
                result = result or new_result

            elif self.operator == Operator.AND:
                result = result and new_result

            elif self.operator == Operator.XOR:
                result = (result or new_result) and not (result and new_result)

            node = node.next_condition
        return not result if not self.negation else result

    def add(self, evaluable: AbstractEvaluable, operator: Operator = None) -> None:
        node = self
        while node.next_condition is not None:
            node = node.next_condition
        node.next_condition = LinkedExpression(expression=evaluable, operator=operator)

    def add_single_variable(self, var: AtomicVariable):
        node = self
        while node.next_condition is not None:
            node = node.next_condition
        node.next_condition = var

    def iterate(self):
        node = self
        while node.next_condition is not None:
            node = node.next_condition
            print(node.expression)
