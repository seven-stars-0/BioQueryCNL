from util.entity import Entity

from predicate.predicate_composite import PredicateComposite
from predicate.subject_object_predicate import SubjectObjectPredicate
from predicate.preconfigured_sop import PreconfiguredSubjectObjectPredicate

# Le OfRelation e OfRelationInstance hanno traduzione in ASP diversa in base al contesto in cui appaiono
# Questa classe contiene le due entità che sono sempre coinvolte: il noun (un tipo senza istanza) e l'object (potrebbe essere istanziato)
class OfRelaltion:
    def __init__(self, noun : Entity, object : Entity):
        self.noun = noun
        self.object = object

    # Converte se stessa nel PredicateComposite che rappresenta la sua traduzione in asp quando si trova
    # nel corpo di una regola
    def body_predicate(self, active : bool, verb : str = None):
        nounSubPredicate = SubjectObjectPredicate(self.noun, active, verb)

        objNounPredicate = PreconfiguredSubjectObjectPredicate(self.noun, True)
        objNounPredicate.asp_predicate(self.object) # Rendiamo object il soggetto preconfigurato del predicato

        # Raggruppiamo i due predicati nel Composite
        res = PredicateComposite()
        res.add(nounSubPredicate)
        res.add(objNounPredicate)
        return res