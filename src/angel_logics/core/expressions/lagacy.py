from src.angel_logics.boolean_models.mutation_restart import Operator
from src.angel_logics.core.abstracts import AbstractEvaluable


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

