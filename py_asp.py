from CNLWizard.cnl_wizard_compiler import CnlWizardCompiler

from util.entity import Entity
from util.rule import Rule
from util.terms_dictionary import TermsDictionary
from util.of_relation import OfRelaltion

from predicate.predicate import Predicate
from predicate.unary_predicate import UnaryPredicate
from predicate.subject_object_predicate import SubjectObjectPredicate
from predicate.preconfigured_sop import PreconfiguredSubjectObjectPredicate
from predicate.predicate_composite import PredicateComposite
from predicate.quantified_predicate import QuantifiedPredicate


def start(asp_rules : list[str]):
    return asp_rules

def type(string):
    return string

def one_word_type(string):
    return string

# Per riconoscere parole come side-effects
def two_words_type(str1, str2):
    return str1 + "-" + str2

def instance(string):
    return string

def entity(type, instance):
    return Entity(type, instance)

def verb(string):
    return string

def positive_number(number):
    return number

# OfRelation
def no_instance(nounType, objType):
    noun = Entity(nounType)
    object = Entity(objType)

    return OfRelaltion(noun, object)

# OfRelationInstance
def with_instance(nounType, object):
    noun = Entity(nounType)

    return OfRelaltion(noun, object)

def of_relation(res : OfRelaltion):
    return res

def query(asp_rules : list[str]):
    return asp_rules

def yes_no(asp_rules : list[str]):
    return asp_rules


def wh(asp_rules : list[str]):
    return asp_rules

# Regole del tipo \ yes :- drug_approved("Epinephrine") \
def is_are(subject : Entity, verb):
    # Regola corrispondente
    rule =  Rule(UnaryPredicate(verb))

    # Fa return come lista per conformità al caso generale
    return [ rule.asp_rule("yes", subject) ]


def do_does(subject : Entity, or_relation_rules : list[Rule]):
    asp_rules = []

    for rule in or_relation_rules:
        TermsDictionary().reset_type_counter()
        asp_rules.append(rule.asp_rule("yes", subject))

    return asp_rules

def what(asp_rules : list[str]):
    return asp_rules

# Questa viene tradotta come what_be_side-effects(SE1) :- drug_side-effect(DRG1, SE1), ...
# dove DRG1 viene usata come soggetto per i restanti predicati
# Da qui la distinzione tra querySubject (cosa stiamo chiedendo) e ruleSubject (chi ci permette di trovarlo)
def what_of_relation(of_relation : OfRelaltion, or_relation_rules : list[Rule]):
    querySubject = of_relation.noun  # Cosa vogliamo estrarre
    ruleSubject = of_relation.object # Il soggetto della query che ci permette di estrarlo

    asp_head = f"what_be_{querySubject.type_plural()}({ querySubject.argument() })"

    asp_rules = []

    # Aggiungiamo il predicato objType_noun(obj.argument(), noun.argument()) (sarebbe drug_side-effect(DRG1, SE1))
    newPredicate = SubjectObjectPredicate(querySubject, True)

    for rule in or_relation_rules:
        TermsDictionary().reset_type_counter()

        rule.insert_predicate(newPredicate)
        asp_rules.append( rule.asp_rule(asp_head, ruleSubject) )

    return asp_rules

# Query del tipo what_be_genes(GN1) :- ... o which_genes(GN1) :- ...
def type_query(subject : Entity, asp_head, rules : list[Rule]):
    asp_rules = []

    for rule in rules:
        TermsDictionary().reset_type_counter()
        asp_rules.append( rule.asp_rule(asp_head, subject))

    return asp_rules

def what_type(type, or_relation_rules : list[Rule]):
    subject = Entity(type)

    # Aggiungiamo la s per scrivere in forma plurale
    asp_head = f"what_be_{subject.type_plural()}({subject.argument()})"

    return type_query(subject, asp_head, or_relation_rules)

def which(type, or_relation_rules : list[Rule]):
    subject = Entity(type)
    asp_head = f"which_{subject.type_plural()}({subject.argument()})"

    return type_query(subject, asp_head, or_relation_rules)

# Ritorna una lista per uniformità con il caso concatenato
def or_relation(single_body : Predicate):
    return [Rule(single_body)]

# Ogni arg rappresenta il corpo di una regola a parte, disgiunta dalle altre
# Per ogni arg creiamo quindi una Rule (che potrebbe venire estesa successivamente)
def or_relation_concat(*args): 
    rules = []

    for arg in args:
        rules.extend(arg)

    return rules

# Questa fa sempre return di un singolo Predicate
def and_relation(predicate : Predicate):
    return predicate

# Raggruppa tutti i Predicate che la compongono in un PredicateComposite
def and_relation_concat(*args):
    res = PredicateComposite()
    for pred in args:
        res.add(pred)
    return res

def predicate_relation(predicate : Predicate): 
    return predicate

def active_relation_existence(verb, object):
    return SubjectObjectPredicate(object, True, verb)

def active_unary_relation(verb):
    return UnaryPredicate(verb)

def active_relation(predicate : Predicate):
    return predicate

def passive_relation_existence(verb, object):
    return SubjectObjectPredicate(object, False, verb)

def active_of_relation(verb, of_relation : OfRelaltion):
    return of_relation.body_predicate(True, verb)

def passive_of_relation(verb, of_relation : OfRelaltion):
    return of_relation.body_predicate(False, verb)

def passive_relation(predicate : Predicate):
    return predicate

# Visto che le versioni active e passive erano identiche le ho racchiuse in un'unica funzione
def quantified_relation_operator(*args):
    items_dict = {'at least': '>=', 'at most': '<=', 'more than': '>', 'less than': '<', 'exactly': '='}
    item = ' '.join(args)
    return items_dict[item]


def active_quantified_relation_operator(*args):
    return quantified_relation_operator(*args)

def passive_quantified_relation_operator(*args):
    return quantified_relation_operator(*args)

def active_quantified_of_relation_operator(*args):
    return quantified_relation_operator(*args)

def passive_quantified_of_relation_operator(*args):
    return quantified_relation_operator(*args)

def active_quantified_relation(*args):
    verb = args[0]
    operator = args[1]
    positive_number = args[2]
    obj_type = args[3]

    object = Entity(obj_type)

    return QuantifiedPredicate(object, operator, positive_number, True)

def passive_quantified_relation(*args):
    verb = args[0]
    operator = args[1]
    positive_number = args[2]
    obj_type = args[3]

    object = Entity(obj_type)

    return QuantifiedPredicate(object, operator, positive_number, False)

def active_quantified_of_relation(*args):
    verb = args[0]
    operator = args[1]
    positive_number = args[2]
    of_relation = args[3]

    return QuantifiedPredicate(of_relation, operator, positive_number, True)


def passive_quantified_of_relation(*args):
    verb = args[0]
    operator = args[1]
    positive_number = args[2]
    of_relation = args[3]

    return QuantifiedPredicate(of_relation, operator, positive_number, False)


