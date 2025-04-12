from abc import ABC, abstractmethod

# Define sb3-like functions
class BaseGraphAlgorithm(ABC):

    @abstractmethod
    def __init__(self):
        pass

    @abstractmethod
    def predict(self, state):
        return