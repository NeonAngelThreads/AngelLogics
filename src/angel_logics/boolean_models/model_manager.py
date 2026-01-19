import os

from src.angel_logics.boolean_models.components.flatten_model import BoolModel
from src.angel_logics.boolean_models.model_loader import ModelLoader


class ModelManager:
    ResourcePath = "\\resources\\models\\"
    BasePath = os.getcwd()
    FileSuffix = ".model"

    model_set = list()

    def load_model(self, model_name: str) -> BoolModel:
        file = open(self.BasePath + self.ResourcePath + model_name + self.FileSuffix)
        model_loader = ModelLoader(file)

        model_loader.load_parameters()
        model_loader.load_defaults()
        model_loader.load_constraints()
        model_loader.init_model(model_name + self.FileSuffix)

        return model_loader.load()

    #def load_all_models(self) -> list[BoolModel]:
    #    self.model_set.append()