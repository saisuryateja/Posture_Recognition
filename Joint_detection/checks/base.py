from abc import ABC, abstractmethod

class PostureCheck(ABC):
    def __init__(self):
        self.name = "BaseCheck"

    @abstractmethod
    def calculate(self, frame,points,render):
        pass

    @abstractmethod
    def handle_input(self, key):
        pass