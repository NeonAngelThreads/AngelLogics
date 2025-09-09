from boolean_models.model_builder import ModelBuilder
from boolean_models.mutation_restart import ModelBool
import os


class ModelManager:
    ResourcePath = "\\resources\\models\\"
    BasePath = os.getcwd()
    FileSuffix = ".model"

    def load_model(self, model_name: str) -> ModelBool:
        file = open(self.BasePath+self.ResourcePath+model_name+self.FileSuffix)
        strings = file.readline()
        if strings.lower().__contains__("parameter"):
            arguments = int(strings.split(" ")[1])
            print(arguments)

            value_strings = file.readline().split(" ")
            builder = ModelBuilder()

            var_name = 0
            for i in range(1, arguments + 1):
                print("adding "+value_strings[i])
                for j in range(int(value_strings[i])):
                    builder.add_variable(var_name)
                    var_name += 1
            builder.build()


if __name__ == '__main__':
    manager = ModelManager()
    manager.load_model("nanoxml")
