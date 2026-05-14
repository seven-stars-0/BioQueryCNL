
# Singleton per mappare stringhe tra di loro
class TermsDictionary:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self.type_argument = {
                "disease" : "DIS",
                "drug" : "DRG",
                "symptoms" : "SYM",
                "synonyms" : "SYN",
                "gene" : "GN",
                "side-effect" : "SE"
            }

            self.type_counter = {}



    def reset_type_counter(self):
        self.type_counter = {}

    # Serve per gestire istanze diverse dello stesso tipo nella stessa regola
    # come DRG1, DRG2 dove non necessariamente DRG1 == DRG2
    def type_count(self, type):
        if type not in self.type_counter:
            self.type_counter[type] = 1
        else:
            self.type_counter[type] += 1
        
        return self.type_counter[type]
