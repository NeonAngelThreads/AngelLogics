from boolean_models.mutation_restart import Operator
from core.Abstracts import AbstractEvaluable
from core.util.Strings import StringUtils


class AtomicVariable(AbstractEvaluable):
    neg = False
    value = True
    name = ""

    def __init__(self, name: str, value: bool = True, negation: bool = True) -> None:
        self.name = name
        self.value = value
        self.neg = negation

    def __eq__(self, other) -> bool:
        return other.name == self.name

    def __str__(self) -> str:
        prefix = "" if self.neg else "-"
        return prefix + self.name

    def evaluate(self, trues_input: list) -> bool:
        if self not in trues_input:
            return True
        if self.neg:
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

        return "(" + result + ")"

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
        return result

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


class Condition(AbstractEvaluable):
    left: AbstractEvaluable = None
    right: AbstractEvaluable = None
    operator = None

    def __init__(self, left: AbstractEvaluable, right: AbstractEvaluable, operator: Operator = Operator.AND):
        self.left = left
        self.right = right
        self.operator = operator

    def __str__(self):
        return "(" + str(self.left) + " " + str(self.operator) + " " + str(self.right) + ")"

    def evaluate(self, inputs) -> bool:
        if self.operator == Operator.IMPLIES:
            return not self.left.evaluate(inputs) or self.right.evaluate(inputs)

        elif self.operator == Operator.OR:
            return self.left.evaluate(inputs) or self.right.evaluate(inputs)

        elif self.operator == Operator.AND:
            return self.left.evaluate(inputs) and self.right.evaluate(inputs)

    def __eq__(self, other):
        return (self.right == other.right and self.left == other.left) and \
               (self.operator == other.operator)

