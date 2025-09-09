from abc import ABC, abstractmethod


class AbstractEvaluable(ABC):
    negation = True

    @abstractmethod
    def evaluate(self, trues_input: list):
        pass

    @str
    def __str__(self):
        pass
