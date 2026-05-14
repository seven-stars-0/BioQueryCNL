from terms_dictionary import TermsDictionary

class Entity:
    def __init__(self, type, instance = None):
        self.type = TermsDictionary().stringToType(type)
        self.instance = instance

    # Per gestire in automatico il risultato in base a instance
    def argument(self):
        if self.instance != None:
            return "\"self.instance\""
        
        # Risultati tipo DRG1, SYN4 ecc.
        # E' SBAGLIATO, PERCHé IL SOGGETTO RIPETE SE STESSO MOLTE VOLTE, MA IL VALORE DOVREBBE ESSERE SEMPRE LO STESSO
        
        return self.type + f"{TermsDictionary().type_counter(self.type)}"