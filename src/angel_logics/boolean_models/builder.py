from src.angel_logics.boolean_models.components.flatten_model import BoolModel
from src.angel_logics.core import CNFExpressionBuilder


class ModelBuilder:
    Model = None
    constraint_builder = CNFExpressionBuilder()

    def __init__(self) -> None:
        self.Model = BoolModel()

    def set_variables(self, total_vars: list[str], max_v: int) -> None:
        converted = [int(i) for i in total_vars]
        self.Model.get_variable_map().set_variables(converted, max_v)

    def set_defaults(self, default_vars: list[str]) -> None:
        converted = [int(j) + sum(self.Model.get_variable_map().total_variables[0: i]) for i, j in enumerate(default_vars)]
        self.Model.get_variable_map().set_default(converted)

    def append_constraint(self, str_constraint: str):
        self.constraint_builder.append(str_constraint)

    def build(self) -> BoolModel:
        self.Model.set_constraint(self.constraint_builder.build())
        return self.Model

    def set_name(self, param: str):
        self.Model.model_name = param

