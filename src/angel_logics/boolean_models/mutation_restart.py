from enum import Enum
import copy


class Operator(Enum):
    AND = 0
    OR = 1
    XOR = 2
    IMPLIES = 3

    def __str__(self) -> str:
        return self.name

    @staticmethod
    def valueOf(string: str) -> "Operator":
        # self._member_names_.__contains__(str)
        if string == "AND":
            return Operator.AND
        elif string == "OR":
            return Operator.OR
        elif string == "XOR":
            return Operator.XOR
        elif string == "IMPLIES":
            return Operator.IMPLIES


class Variable:
    val = False
    id = None

    def __init__(self, id="", val=False):
        self.var = val
        self.id = id

    def __eq__(self, other):
        return other.id == self.id


class Condition:
    begin = None
    target = None
    operator = None

    left_negative = True
    right_negative = False

    def __init__(self, begin: Variable, target: Variable, operator: Operator,
                 negations: tuple[bool, bool] = (True, False)):
        self.begin = begin
        self.target = target
        self.operator = operator
        self.left_negative = negations[0]
        self.right_negative = negations[1]

    def evaluate(self, inputs) -> bool:
        if self.operator == Operator.IMPLIES:
            if self.begin in inputs:
                if not self.left_negative:
                    return True
                if self.target in inputs:
                    return self.right_negative
                else:
                    return not self.right_negative
            else:
                return True

        elif self.operator == Operator.OR:
            if self.begin in inputs and self.target in inputs:
                return self.right_negative or self.left_negative
            else:
                return True

        elif self.operator == Operator.AND:
            print(self.target in inputs, self.begin in inputs)
            if not self.right_negative or not self.left_negative:
                if self.target in inputs or self.begin in inputs:
                    return False
            else:
                if self.target in inputs and self.begin in inputs:
                    return True
                else:
                    return False

    def __eq__(self, other):
        return (self.target == other.right and self.begin == other.left) and \
               (self.operator == other.operator and self.right_negative == other.right_negative) and \
               (self.left_negative == other.left_negative)
    # def set_next(self, next_condition: Condition):
    #    self.next = next_condition


class Expression:
    left = None
    right = None
    operator = None
    conditions = 0

    def __init__(self, left: any, operator: Operator, right: any):
        self.left = left
        self.operator = operator
        self.right = right

    def evaluate(self, inputs: list) -> bool:
        if self.operator == Operator.AND:
            return self.left.evaluate(inputs) and self.right.evaluate(inputs)
        elif self.operator == Operator.OR:
            return self.left.evaluate(inputs) or self.right.evaluate(inputs)
        elif self.operator == Operator.IMPLIES:
            return not self.left.evaluate(inputs) or self.right.evaluate(inputs)
        elif self.operator == Operator.XOR:
            return self.left.evaluate or self.right.evaluate(inputs) and not (self.left.evaluate(inputs) and self.right.
                                                                              evaluate(inputs))


a = Variable("a")
b = Variable("b")
c = Variable("c")
d = Variable("d")
e = Variable("e")
f = Variable("f")

a_b = Condition(a, b, Operator.IMPLIES, (True, False))
b_a = Condition(b, a, Operator.IMPLIES, (True, False))
c_d = Condition(c, d, Operator.IMPLIES, (True, False))
c_e = Condition(c, e, Operator.IMPLIES, (True, False))
d_c = Condition(d, c, Operator.IMPLIES, (True, False))
d_e = Condition(d, e, Operator.IMPLIES, (True, False))
e_c = Condition(e, c, Operator.IMPLIES, (True, False))
e_d = Condition(e, d, Operator.IMPLIES, (True, False))
a_f = Condition(a, f, Operator.IMPLIES, (False, True))
f_e = Condition(f, e, Operator.IMPLIES, (True, False))

# expr = Expression(a_b, Operator.AND, c_d)
# expr2 = Expression(expr, Operator.AND, c_e)

variable_list = [a, b, c, d, e, f]
condition_list = [a_b, b_a, c_d, c_e, d_c, d_e, e_c, e_d, a_f, f_e]


class ModelBool:
    contra = None

    def __init__(self, expression: Expression):
        self.contra = expression

    def mutation1(self, position: Condition, key=0) -> None:
        """
        To alter a logic negation (logic NOT) on specified position. applies to itself
        :param position: to definite which condition in the expression should be mutated.
        :param key: to target either left proposition or right proposition. (0 or 1) example: (~)p->q when key=0, then p->q,
                    when key=1, then (-)p->(-)q, "0" is represented "left", and "1" is represented "right"
        :return: None
        """
        cond = self.contra
        while type(self.contra.left) == Expression:
            if cond.left == position:
                cond.left.right_negative = not cond.left.right_negative
                break
            elif cond.right == position:
                cond.right.right_negative = not cond.right.right_negative
                break
            else:
                cond = cond.left

    def mutation(self, position: int, operation: Operator = Operator.IMPLIES):
        arrow = 0
        cond = self.contra
        while True:
            if arrow == position:
                if type(cond) == Expression:
                    cond.right.operator = operation
                    cond.right.right_negative = not cond.right.right_negative
                else:
                    cond.operator = operation
                    cond.right_negative = not cond.right_negative
                break
            else:
                arrow += 1
                cond = cond.left

    def disjunction(self, break_point: int) -> None:
        """
        To disconnect the expression into two, and conjunct them with "logic AND" operator, then apply to itself
        :param break_point: the index of point to split, 1 < break_point < condition amount - 1
        :return: None
        """
        left = self.contra
        count = 1
        conditions = self.contra.conditions
        cond_list = list()
        oper_list = list()
        while type(self.contra.left) == Expression and (count <= break_point < self.contra.conditions):
            if count == break_point:
                cond_list.append(left.right)
                right = expr_builder(cond_list, oper_list)
                left = left.left
                self.contra = Expression(left, Operator.AND, right)
                # print(len(cond_list))
                break
            cond_list.append(left.right)
            oper_list.append(left.operator)
            left = left.left
            count += 1
        self.contra = self.contra.left
        self.contra = conditions

    def getConditionAmount(self) -> int:
        return self.contra.conditions

    def evaluate(self, ips: list[Variable]) -> bool:
        return self.contra.evaluate(ips)


def expr_builder(conditions: list, operators: list[Operator]) -> Expression:
    expr = None
    # if len(conditions) != len(operators) + 1:
    #     raise ValueError
    while len(operators) < len(conditions) - 1:
        operators.append(Operator.AND)
    for i, ope in enumerate(operators):
        if expr is None:
            expr = Expression(conditions[i], ope, conditions[i + 1])
        else:
            if i + 1 >= len(conditions):
                break
            expr = Expression(expr, ope, conditions[i + 1])

    if expr is not None:
        expr.conditions = len(conditions)
    return expr


expr = expr_builder(condition_list, [
    Operator.AND,
    Operator.AND,
    Operator.AND,
    Operator.AND,
    Operator.AND,
    Operator.AND,
    Operator.AND,
]
                    )

# print(expr)

# inputs = [a, c, f]

# a = Mb1.evaluate(inputs)

# print(a)

# mutants = [copy.copy(Mb1), copy.copy(Mb1)]

# print(mutants)
SIZE = 4

if __name__ == '__main__':

    Mb1 = ModelBool(expr)

    SPAM_disjunction = []
    SPAM_mutation = []
    INPUTS = []

    for i in range(len(variable_list)):
        for j in range(i + 1, len(variable_list)):
            # print(variable_list[i].id + ", " + variable_list[j].id)

            I = [variable_list[i], variable_list[j]]

            if Mb1.evaluate(I):
                INPUTS.append(I)

    conditionAmount = Mb1.getConditionAmount()
    print(conditionAmount)

    for i in range(1, conditionAmount):
        Mb = copy.deepcopy(Mb1)
        Mb.disjunction(i)
        SPAM_disjunction.append(Mb)

    for target in range(0, conditionAmount):
        Mb = copy.deepcopy(Mb1)
        Mb.mutation(target)
        SPAM_mutation.append(Mb)

    # print(SPAM_mutation)
    # --TEST--

    # r = copy.deepcopy(a_b)
    # test = [a_b]
    # print("d == d.copy(): " +str( r in test))
    total = len(SPAM_mutation)
    killed = 0

    for model in SPAM_mutation:
        for test_case in INPUTS:
            if not model.evaluate(test_case):
                killed += 1
                break

    print("(mutant) kill: {}, total: {}".format(killed, total))

    total = len(SPAM_disjunction)
    killed = 0
    for model in SPAM_disjunction:
        for test_case in INPUTS:
            if not model.evaluate(test_case):
                killed += 1
                break

    print("(disjunction) kill: {}, total: {}".format(killed, total))
