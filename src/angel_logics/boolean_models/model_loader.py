from src.angel_logics.boolean_models import ModelBuilder
from src.angel_logics.boolean_models.components.flatten_model import BoolModel
from src.angel_logics.core import StringUtils


class ModelLoader:
    target_file = None
    builder = ModelBuilder()
    def __init__(self, file) -> None:
        self.target_file = file

    def load(self) -> BoolModel:
        return self.builder.build()

    def load_parameters(self):
        strings = self.target_file.readline()
        if strings.lower().__contains__("parameter"):
            arguments: int = int(strings.split(">")[1])

            value_strings = self.target_file.readline().split(" ")
            var_name = 0
            for i in range(1, arguments + 1):
                var_name += int(value_strings[i])
            self.builder.set_variables(value_strings[1:], var_name)

    def load_defaults(self):
        string = self.target_file.readline()
        while "default" not in string.lower():
            string = self.target_file.readline()
        default_values = self.target_file.readline().strip().split(" ")
        self.builder.set_defaults(default_values)

    def load_constraints(self):
        string = self.target_file.readline()
        while "constraint" not in string.lower():
            string = self.target_file.readline()
        constraint_count: int = int(string.split(">")[1])

        for index in range(constraint_count):
            ci = StringUtils.normalize_string(self.target_file.readline())
            self.builder.append_constraint(ci)

    def init_model(self, model_file_name: str):
        self.builder.set_name(file)



