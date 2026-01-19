from src.angel_logics.core.abstracts import AbstractEvaluable
from src.angel_logics.core.expressions import AtomicVariable

class FlattenVariableMap:
    variable_count = 0
    total_variables: list[int] = list()
    default: list[int] = list()

    def set_default(self, default: list[int]) -> None:
        self.default = default

    def set_variables(self, variables: list[int], total: int) -> None:
        self.total_variables = variables
        self.variable_count = total

    def set_var_count(self, count: int):
        self.variable_count = count

    def has(self, variable_number: int) -> bool:
        return 0 <= variable_number < self.variable_count

    def find_variable(self, index: int, inner_index: int) -> int | None:
        if len(self.total_variables) <= index:
            return None
        elif self.total_variables[index] < inner_index + 1:
            return None
        return sum(self.total_variables[0:index]) + inner_index + 1


class BoolModel(AbstractEvaluable):
    constraint: AbstractEvaluable = None
    model_name = ""
    solver: None
    flatten_variable_container: FlattenVariableMap = FlattenVariableMap()

    def __init__(self, boolean_constraint: AbstractEvaluable = None) -> None:
        self.constraint = boolean_constraint

    def set_constraint(self, boolean_expression: AbstractEvaluable) -> None:
        self.constraint = boolean_expression
        self.solver = boolean_expression

    def set_total_variable(self, var_count: int) -> None:
        self.flatten_variable_container.set_var_count(var_count)

    def get_variable_map(self) -> FlattenVariableMap:
        return self.flatten_variable_container

    def has_variable(self, var_inst: AtomicVariable) -> bool:
        try:
            return self.flatten_variable_container.has(int(var_inst.name))
        except TypeError as ignore:
            return False

    def evaluate(self, trues_input: list) -> bool:
        trues_input = [int(j) + sum(self.flatten_variable_container.total_variables[0: i]) for i, j in enumerate(trues_input)]
        return self.constraint.evaluate(trues_input)

    def evaluate_with_solver(self, var_input: list):
        trues_input = [int(j) + sum(self.flatten_variable_container.total_variables[0: i]) for i, j in enumerate(var_input)]
        return self.solver.solve(assumptions=trues_input)

    def info(self):
        var_map = self.flatten_variable_container
        print(
            "Model Name: " + self.model_name
        )
        print("    - Total Parameters: " + str(len(var_map.total_variables)))
        print("    - Flatten Boolean Variables: " + str(var_map.variable_count))
        print("    - Default Parameter Configuration: " + str(var_map.default))
        print("    - Model Constraints: " + str(self.constraint))

