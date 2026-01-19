from copy import deepcopy
from enum import Enum

from src.angel_logics.core.expressions.components.logic_operators import Operator
from src.angel_logics.core.abstracts import AbstractEvaluable
from src.angel_logics.core.expressions.logic_expression import LinkedExpression, AtomicVariable
from src.angel_logics.core.util.strings import StringUtils

from pysat.formula import CNF
from pysat import solvers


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
        return str(evaluable_object)

    @staticmethod
    def from_text(text_expr):
        ExpressionSerializer().serialize(StringUtils.normalize_string(text_expr))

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
                    var = ExpressionSerializer().serialize(self.sub[0]).set_negation(neg)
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


class CNFExpressionBuilder:
    variables_operator = Operator.OR
    clauses_operator = Operator.AND

    builder = ExpressionBuilder()
    clauses = list()

    def __init__(self):
        CNFExpressionBuilder.from_string = CNFExpressionBuilder.of

    def with_default_variables_operator(self, operator: Operator) -> "CNFExpressionBuilder":
        self.variables_operator = operator
        return self

    def with_default_clauses_operator(self, operator: Operator) -> "CNFExpressionBuilder":
        self.clauses_operator = operator
        return self

    @staticmethod
    def of(string_expr: str) -> LinkedExpression:
        normalized_expr = StringUtils.normalize_string(string_expr)
        return ExpressionSerializer().serialize(normalized_expr)

    @staticmethod
    def from_string(string_expr: str) -> LinkedExpression:
        return CNFExpressionBuilder.of(string_expr)

    def get_builder(self):
        return self.builder

    def append(self, sub_expr: str):
        sub_builder = deepcopy(ExpressionBuilder())
        linked_expr = StringUtils.normalize_string(sub_expr).split(" ")
        self.clauses.append([int(i) for i in linked_expr])
        for var in linked_expr:
            atom_var = AtomicVariable.from_text(var)
            sub_builder.add_clause(atom_var, self.variables_operator)
        self.builder.add_clause(sub_builder.build(), self.clauses_operator)

    def construct(self):
        print(self.clauses)
        return solvers.Glucose42(bootstrap_with=self.clauses)

    def build(self) -> LinkedExpression:
        return self.builder.build()