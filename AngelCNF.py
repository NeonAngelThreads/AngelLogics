from boolean_models.mutation_restart import Variable, Operator
from core.boolean_expression.Condition import Condition, AtomicVariable, LinkedExpression
from core.boolean_expression.builders import ExpressionSerializer
from core.util.Strings import StringUtils

A = Variable("a")
B = Variable("b")
C = Variable("c")


# print(aOrB.evaluate([A, B]))


a = AtomicVariable("a", negation=False)
b = AtomicVariable("b", negation=False)
c = AtomicVariable("c", negation=False)
d = AtomicVariable("d", negation=False)  # negation = False means neg

condition = Condition(c, d)
condition2 = Condition(condition, a)

# expression = builder\
#     .addExpr(a, Operator.AND)\
#     .addExpr(b)\
#     .addExpr(d)\
#     .addExpr(condition)\
#     .addExpr(condition2)\
#     .build()
#

class BooleanExpressions:
    @staticmethod
    def of(string_expr: str) -> LinkedExpression:
        normalized_expr = StringUtils.normalize_string(string_expr)
        return ExpressionSerializer().serialize(normalized_expr)

    @staticmethod
    def from_string(string_expr: str) -> LinkedExpression:
        return BooleanExpressions.of(string_expr)

# print(extract_sub_expression("-c IMPLIES () AND (((a OR b) OR j) AND i)"))


# print(ExpressionSerializer.deserialize(expression))
expr = BooleanExpressions.of("a AND -(b AND -c)")
print(ExpressionSerializer.deserialize(expr))

bo = expr.evaluate([a, b, c])

print(bo)

# print(splitSub("ascasc()"))




