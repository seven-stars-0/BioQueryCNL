from predicate.predicate import Predicate
from util.entity import Entity
from util.terms_dictionary import TermsDictionary

class SubjectObjectPredicate(Predicate):
    def __init__(self, object : Entity, active : bool, verb : str = None):
        self.object = object
        self.active = active
        self.verb = verb

    def asp_predicate(self, subject : Entity):
        # I verbi simmetrici (es. "react") collocano l'istanza come primo
        # argomento anche in forma attiva: si comportano come il passivo
        symmetric = TermsDictionary().symmetric_verbs
        active = self.active and (self.verb not in symmetric)

        rule_subject = subject if active else self.object
        rule_object = self.object if active else subject

        # Se il verbo e' un'eccezione lessicale, il nome del predicato deriva dal
        # verbo anziche' dalla coppia di tipi (es. treat -> treats_disease)
        exceptions = TermsDictionary().verb_exceptions
        if self.verb is not None and self.verb in exceptions:
            predicate_name = exceptions[self.verb]
            return f"{predicate_name}({rule_subject.argument()}, {rule_object.argument()})"

        # Se la coppia di tipi ha un ordine canonico nell'ontologia, lo si rispetta
        # anteponendo il tipo canonico, a prescindere dal ruolo sintattico
        st, ot = rule_subject.predicate_type(), rule_object.predicate_type()
        first, second = rule_subject, rule_object
        for a, b in TermsDictionary().canonical_order:
            if {st, ot} == {a, b} and st != a:
                first, second = rule_object, rule_subject
                st, ot = ot, st
                break

        return f"{st}_{ot}({first.argument()}, {second.argument()})"

    