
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

            # Eccezioni lessicali: verbi che nel dataset di riferimento generano
            # un nome di predicato basato sul verbo anziche' sui tipi (es. "treat"
            # tra un drug e una disease produce treats_disease, non drug_disease).
            # Ricavate dagli esempi forniti dagli autori.
            self.verb_exceptions = {
                "treat": "treats_disease",
                "treated": "treats_disease",
            }

            # Verbi simmetrici che, pur essendo grammaticalmente attivi, nel dataset
            # di riferimento collocano l'istanza specifica come primo argomento
            # (es. "react with"). Ricavati dagli esempi forniti dagli autori.
            self.symmetric_verbs = {"react"}

            # Ordine canonico di alcune coppie di tipi: l'ontologia di riferimento
            # nomina certe relazioni con un ordine fisso dei tipi, indipendente dal
            # ruolo sintattico (es. tra disease e gene il predicato e' sempre
            # disease_gene). Coppie ricavate dagli esempi forniti dagli autori.
            self.canonical_order = [("disease", "gene")]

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
