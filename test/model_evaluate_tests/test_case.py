from src.angel_logics.boolean_models import ModelManager
from src.angel_logics.core import AtomicVariable

if __name__ == '__main__':
    manager = ModelManager()
    model = manager.load_model("nanoxml")

    var1 = AtomicVariable('10')
    var2 = AtomicVariable('11')

    boolean_input = [1,0,1,0,0,3,1]
    model.info()