from predicate.predicate import Predicate
from util.entity import Entity

class PredicateComposite(Predicate):
    def __init__(self):
        self.predicates = []

    def addPredicate(self, predicate : Predicate):
        self.predicates.append(predicate)
        return self

    def asp_predicate(self, subject : Entity):
        asp_predicates = []

        for predicate in self.predicates:
            asp_predicates.append(predicate.asp_predicate(subject))

        return asp_predicates

    