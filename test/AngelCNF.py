from src.angel_logics.core import AtomicVariable
from src.angel_logics.core.expressions import CNFExpressionBuilder, ExpressionSerializer

a = AtomicVariable("a", negation=False)
b = AtomicVariable("b", negation=False)
c = AtomicVariable("c", negation=False)
d = AtomicVariable("d", negation=False)  # negation = False means neg

expr = CNFExpressionBuilder.of("a AND -(b AND -c)")


if __name__ == '__main__':
    print(ExpressionSerializer.deserialize(expr))

    bo = expr.evaluate([a, b, c])
    print(bo)

    be = CNFExpressionBuilder()
    be.append("1 4 -2 -5 2")
    be.append("0 1 -2 7")

    print(be.build())

