from src.angel_logics.core.expressions import ExpressionSerializer

if __name__ == '__main__':

    expression = ExpressionSerializer.from_text("-c IMPLIES () AND (((a OR b) OR j) AND i)")

    print(ExpressionSerializer.deserialize(expression))