from util.terms_dictionary import TermsDictionary

class Entity:
    def __init__(self, type, instance = None):
        # Normalizza in forma singolare
        self.type = type[:-1] if type.endswith("s") else type
        self.argument_cache = f"\"{instance}\"" if instance != None else None

    # Per gestire in automatico il termine da usare come argomenti dei predicati
    # Serve mantenere la cache perché argument potrebbe essere usato più volte, come nel caso di subject
    # e nelle OfRelationInstance nel corpo di una regola
    def argument(self):
        if self.argument_cache == None:
            # Risultati del tipo DRG1, SYN4...
            self.argument_cache = TermsDictionary().type_to_argument(self.type)
       
        return self.argument_cache
    
    def type_plural(self):
        return self.type + "s"

    # Nome del tipo per l'uso nei predicati ASP: rimuove i trattini,
    # che non sono ammessi negli identificatori di predicato (es. side-effect -> sideeffect)
    def predicate_type(self):
        return self.type.replace("-", "")