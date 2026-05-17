from predicate.predicate import Predicate
from util.entity import Entity

# E' un caso particolare di SubjectObjectPredicate, dove il soggetto viene fornito in input
# prima dei loop che assegnano il soggetto della query. Questo serve nelle OfRelation, dove compare il predicato
# objType_nounType(OBJ, N), dove obj è il soggetto del predicato, che non deve essere sostituito da subject
class PreconfiguredSubjectObjectPredicate(Predicate):
    def __init__(self, object : Entity, active : bool):
        super().__init__(object, active)
        self.asp_predicate_cache = None

    # Per favore dimmi che ti ricordi il perché di questa cosa, non hai ancora l'alzheimer o come si scrive
    def asp_predicate(self, subject : Entity):

        # Il predicato ASP viene calcolato solo con il primo subject che gli viene fornito in input
        # Se successivamente asp_predicate venisse chiamata con un altro subject, restituisce comunque la cache
        if self.asp_predicate_cache == None:
            self.asp_predicate_cache = super().asp_predicate(subject)

        return self.asp_predicate_cache