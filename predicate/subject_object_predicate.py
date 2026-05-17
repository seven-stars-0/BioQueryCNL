from predicate.predicate import Predicate
from util.entity import Entity

class SubjectObjectPredicate(Predicate):
    def __init__(self, object : Entity, active : bool):
        self.object = object
        self.active = active

    # Per favore dimmi che ti ricordi il perché di questa cosa, non hai ancora l'alzheimer o come si scrive
    def asp_predicate(self, subject : Entity):
        rule_subject = subject if self.active else self.object
        rule_object = self.object if self.active else subject
        
        # TODO: SERVE ANCHE RICONOSCERE IL CASO PARTICOLARE treats_disease, mannaggia al cazzo
        return f"{rule_subject.type}_{rule_object.type}({rule_subject.argument()}, {rule_object.argument()})"    

    