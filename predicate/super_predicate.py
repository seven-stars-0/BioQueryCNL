from predicate.predicate import Predicate
from util.entity import Entity

class PredicateComposite(Predicate):
    def __init__(self):
        self.predicates = []

    def add(self, predicate : Predicate):
        self.predicates.append(predicate)

    def asp_predicate(self, subject : Entity):
        asp_predicates = []

        for predicate in self.predicates:
            asp_predicates.append(predicate.asp_predicate(subject))

        return asp_predicates

    