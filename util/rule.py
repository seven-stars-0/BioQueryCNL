from predicate.predicate import Predicate
from entity import Entity

# LE REGOLE DEVONO ESSERE CREATE A LIVELLO DI OR_RELATION
class Rule:
    def __init__(self, body : list[Predicate]):
        self.body = body

    # Ogni regola è indipendente dalle altre, quindi usa il proprio sistema di indici
    def asp_rule(self, asp_head : str, subject : Entity):
        asp_predicates = []

        # Traduce tutti i predicati nel loro formato ASP
        for predicate in self.body:
            asp_predicates.append(predicate.asp_predicate(subject))

        asp_body = ", ".join(asp_predicates) + "."

        return asp_head + " :- " + asp_body