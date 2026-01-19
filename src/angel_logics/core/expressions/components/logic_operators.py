from enum import Enum


class Operator(Enum):
    AND = 0
    OR = 1
    XOR = 2
    IMPLIES = 3
    UNKNOWN = 4

    def __str__(self) -> str:
        return self.name

    @staticmethod
    def valueOf(string: str) -> "Operator":
        if string.upper() == "AND":
            return Operator.AND
        elif string.upper() == "OR":
            return Operator.OR
        elif string.upper() == "XOR":
            return Operator.XOR
        elif string.upper() == "IMPLIES":
            return Operator.IMPLIES
        else:
            return Operator.UNKNOWN