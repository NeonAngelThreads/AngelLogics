from src.angel_logics.boolean_models import ModelManager

if __name__ == '__main__':
    manager = ModelManager()
    model = manager.load_model("nanoxml")

    print(model.constraint)
    print(model.get_variable_map().default)
    print(model.get_variable_map().variable_count)