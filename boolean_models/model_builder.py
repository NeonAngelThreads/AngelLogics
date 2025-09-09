from boolean_models.mutation_restart import Variable


class ModelBuilder:
    VariableMap = dict()

    def add_variable(self, var: int) -> None:
        self.VariableMap[var] = Variable(str(var))

    def build(self) -> None:
        print(self.VariableMap.values())
