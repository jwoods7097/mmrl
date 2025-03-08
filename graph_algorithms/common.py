from abc import ABC, abstractmethod

class BaseGraphAlgorithm(ABC):

    @abstractmethod
    def __init__(self):
        pass

    @abstractmethod
    def predict(self, state):
        return