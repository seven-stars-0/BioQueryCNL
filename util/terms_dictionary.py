
# Singleton per mappare stringhe tra di loro
class TermsDictionary:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self.type_argument = {
                "disease" : "DIS",
                "drug" : "DRG",
                "symptom" : "SYM",
                "synonym" : "SYN",
                "gene" : "GN",
                "side-effect" : "SE"
            }

            # Dizionario che conserva il numero di istanze diverse dello stesso tipo in una regola
            self.type_counter = {}
            self._initialized = True

    def reset_type_counter(self):
        self.type_counter = {}

    # Serve per gestire istanze diverse dello stesso tipo nella stessa regola
    # Restituisce valori come DRG1, DRG2 ecc. in base a quante volte un tipo viene usato nel corpo di
    # una regola, per differenziare le istanze. 
    def type_to_argument(self, type):
        if type not in self.type_counter:
            self.type_counter[type] = 1
        else:
            self.type_counter[type] += 1
        
        return f"{self.type_argument[type]}{self.type_counter[type]}"
