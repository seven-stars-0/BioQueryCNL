from predicate.predicate import Predicate
from predicate.subject_object_predicate import SubjectObjectPredicate
from util.of_relation_predicate import OfRelaltion
from util.entity import Entity

class QuantifiedPredicate(Predicate):

    # Nelle OfRelation sono coinvolte più entità, infatti OfRelation è solo un insieme di due entità
    def __init__(self, entities, operator : str, positive_number : int, active : bool):
        self.operator = operator
        self.positive_number = positive_number
        self.active = active

        self.object = entities if isinstance(entities, Entity) else None
        self.of_rel = entities if isinstance(entities, OfRelaltion) else None


    # Il not serve perché in SubObjPred viene fatta nuovamente un inversione tra rule_obj e rule_sub, portando
    # a predicati passivi che dovrebbero essere attivi, e viceversa
    # Regole del tipo #count {SUB : subType_objType(SUB, OBJ)} >= 2
    # dove il soggetto del SubObjPredicate cambia in base ad active
    def _obj_asp_condition(self, rule_subject : Entity, rule_object : Entity):
        return SubjectObjectPredicate(rule_object, not self.active).asp_predicate(rule_subject)

    # Regole del tipo #count{ SYM1 : disease_symptom("Asthma",SYM1), drug_symptom(DRG1,SYM1) }
    def _of_rel_asp_condition(self, rule_subject : Entity):
        return ", ".join(self.of_rel.body_predicate(self.active).asp_predicate(rule_subject))

    def asp_predicate(self, subject : Entity):
        counted_entity = self.object if self.object != None else self.of_rel.noun
        condition = ""

        if self.object != None:
            condition = SubjectObjectPredicate(counted_entity, self.active).asp_predicate(subject)
        else:
            rule_subject = subject if self.active else self.of_rel.noun
            condition = self._of_rel_asp_condition(rule_subject)
        
        return f"#count {{{counted_entity.argument()} : {condition}}} {self.operator} {self.positive_number}"
    
