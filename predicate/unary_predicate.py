from predicate.predicate import Predicate
from util.entity import Entity

class UnaryPredicate(Predicate):
    def __init__(self, verb):
        self.verb = verb

    def asp_predicate(self, subject : Entity):
        return f"{subject.predicate_type()}_{self.verb}({subject.argument()})"