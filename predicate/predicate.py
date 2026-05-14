from abc import ABC, abstractmethod
from util.entity import Entity

class Predicate(ABC):
    @abstractmethod
    def asp_predicate(self, subject : Entity):
        pass