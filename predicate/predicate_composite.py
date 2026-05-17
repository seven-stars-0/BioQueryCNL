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
            asp_pred = predicate.asp_predicate(subject)

            # Strutture nidificate di PredicateComposite devono restituire comunque una lista di stringhe
            if isinstance(asp_pred, list):
                asp_predicates.extend(asp_pred)
            else:
                asp_predicates.append(asp_pred)

        return asp_predicates

    