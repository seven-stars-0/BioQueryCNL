from predicate.predicate import Predicate
from util.entity import Entity

# LE REGOLE DEVONO ESSERE CREATE A LIVELLO DI OR_RELATION
class Rule:
    def __init__(self, body : list[Predicate]):
        self.body = body

    # Si può anche chiamare con un solo Predicate
    def __init__(self, predicate : Predicate):
        self.body = [predicate]

    # Questo è usato in OfRelationPredicate, per le WhatQuery che richiedono di aggiungere un predicato
    def insert_predicate(self, predicate : Predicate):
        self.body.insert(0, predicate)


    # Ogni regola è indipendente dalle altre, quindi usa il proprio sistema di indici
    def asp_rule(self, asp_head : str, subject : Entity):
        asp_predicates = []

        # Traduce tutti i predicati nel loro formato ASP
        for predicate in self.body:
            asp_pred = predicate.asp_predicate(subject)

            # PredicateComposite restituisce una lista, che qui estende asp_predicates
            if isinstance(asp_pred, list):
                asp_predicates.extend(asp_pred)
            else:
                asp_predicates.append(asp_pred) 

        asp_body = ", ".join(asp_predicates) + "."

        return asp_head + " :- " + asp_body