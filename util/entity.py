from util.terms_dictionary import TermsDictionary

class Entity:
    def __init__(self, type, instance = None):
        self.type = TermsDictionary().stringToType(type)
        self.argument_cache = f"\"{instance}\"" if instance != None else None

    # Per gestire in automatico il termine da usare come argomenti dei predicati
    # Serve mantenere la cache perché argument potrebbe essere usato più volte, come nel caso di subject
    # e nelle OfRelationInstance nel corpo di una regola
    def argument(self):
        if self.argument_cache == None:
            # Risultati del tipo DRG1, SYN4...
            self.argument_cache = self.type + f"{TermsDictionary().type_count(self.type)}"
       
        return self.argument_cache