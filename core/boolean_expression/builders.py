from copy import deepcopy
from enum import Enum

from boolean_models.mutation_restart import Operator
from core.Abstracts import AbstractEvaluable
from core.boolean_expression.Condition import LinkedExpression, AtomicVariable
from core.util.Strings import StringUtils


class WaitFor(Enum):
    LEFT_EXPR = 1
    RIGHT_EXPR = 2
    OPERATOR = 3

class ExpressionBuilder:
    Expression = None

    def __init__(self):
        self.Expression = deepcopy(LinkedExpression())

    def add_clause(self, sub_expression: AbstractEvaluable, operator: Operator = Operator.OR) -> "ExpressionBuilder":
        if self.Expression.expression is None:
            self.Expression.expression = sub_expression
            self.Expression.operator = operator
        else:
            self.Expression.add(sub_expression, operator)
        return self

    def build(self) -> LinkedExpression:
        return self.Expression

    def clear(self) -> "ExpressionBuilder":
        self.Expression = None
        self.Expression = LinkedExpression()
        return self



class ExpressionSerializer:
    sub: str = ""

    @staticmethod
    def deserialize(evaluable_object: AbstractEvaluable) -> str:
        # print(isinstance(evaluable_bject, LinkedCondition))
        return str(evaluable_object)

    def serialize(self, logic_expression: str) -> LinkedExpression:
        wait = WaitFor.LEFT_EXPR
        e_builder = deepcopy(ExpressionBuilder())

        var = None
        operator = None
        self.sub: list[str] = StringUtils.extract_sub_expression(logic_expression)
        if self.sub != "":
            for expr in self.sub:
                logic_expression = logic_expression.replace("("+expr+")", "@")
        for char in logic_expression.split(" "):
            if wait == WaitFor.LEFT_EXPR or wait == WaitFor.RIGHT_EXPR:
                neg: bool = not (char.__contains__("-"))
                char = char.replace("-", "")
                if char == "@":
                    var = ExpressionSerializer().serialize(self.sub[0])
                    self.sub.pop(0)
                else:
                    var = AtomicVariable(char, negation=neg)
                wait = WaitFor.OPERATOR
            elif wait == WaitFor.OPERATOR:
                operator = Operator.valueOf(char)
                e_builder.add_clause(var, operator)
                wait = WaitFor.RIGHT_EXPR
        if var is not None:
            e_builder.add_clause(var, operator)
        return e_builder.build()