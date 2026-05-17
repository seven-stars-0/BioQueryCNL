from util.entity import Entity

# Le OfRelation e OfRelationInstance hanno traduzione in ASP diversa in base al contesto in cui appaiono
# Questa classe contiene le due entità che sono sempre coinvolte: il noun (un tipo senza istanza) e l'object (potrebbe essere istanziato)
class OfRelaltion:
    def __init__(self, noun : Entity, object : Entity):
        self.noun = noun
        self.object = object
