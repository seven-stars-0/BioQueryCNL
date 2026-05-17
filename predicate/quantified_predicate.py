from predicate.predicate import Predicate
from predicate.subject_object_predicate import SubjectObjectPredicate
from util.entity import Entity

class QuantifiedPredicate(Predicate):
    def __init__(self, obj_type : str, operator : str, positive_number : int, active : bool):
        self.object = Entity(obj_type)
        self.operator = operator
        self.positive_number = positive_number
        self.active = active

    def asp_predicate(self, subject : Entity):
        rule_subject = subject if self.active else self.object
        rule_object = self.object if self.active else subject

        asp_subObjPredicate = SubjectObjectPredicate(rule_object, self.active).asp_predicate(rule_subject)

        # Regole del tipo #count {SUB : subType_objType(SUB, OBJ)} >= 2
        # dove il soggetto del SubObjPredicate cambia in base ad active
        return f"#count {{{rule_subject.argument()} : {asp_subObjPredicate}}} {self.operator} {self.positive_number}"