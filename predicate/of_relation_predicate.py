from predicate.predicate import Predicate

# Queste gestiscono l'objectIndex dei Predicate di cui è composta, in modo da rendere gli indici corretti
# questa sarà una rottura di coglioni astronomica, ma è molto carina come cosa
class OfRelaltion(Predicate):
    def __init__(self, noun):
        self.noun = nountype, instance = None
        self.type = type
        self.instance = instance

    # Chiamata dalle what rules
    ## QUESTE SI DEVONO TRASFORMARE IN PREDICATE
    def what_asp(self):
        pass
    
    # Chiamata dalle active rules
    def active_asp(self):
        pass

