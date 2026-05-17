from CNLWizard.cnl_wizard_compiler import CnlWizardCompiler

from util.entity import Entity
from util.rule import Rule
from util.terms_dictionary import TermsDictionary
from util.of_relation_predicate import OfRelaltion

from predicate.predicate import Predicate
from predicate.unary_predicate import UnaryPredicate
from predicate.subject_object_predicate import SubjectObjectPredicate
from predicate.preconfigured_sop import PreconfiguredSubjectObjectPredicate
from predicate.super_predicate import PredicateComposite
from predicate.quantified_predicate import QuantifiedPredicate

def start(asp_rules : list[str]):
    return asp_rules

def type(string):
    return string

def instance(string):
    return string

def verb(string):
    return string

def noun(string):
    return string

def positive_number(number):
    return number

def question_mark(sym):
    return None

def no_instance(noun, type):
    object = Entity(type)

    return OfRelaltion(noun, object)

def with_instance(noun, type, instance):
    object = Entity(type, instance)

    return OfRelaltion(noun, object)

def of_relation(of_rel : OfRelaltion):
    return of_rel


def query(asp_rules : list[str], question_mark):
    return asp_rules


def yes_no(asp_rules : list[str]):
    return asp_rules


def wh(asp_rules : list[str]):
    return asp_rules

# TODO: QUESTE DEVONO FARE RETURN DI UNA RULE
def is_are(type, instance, verb):
    subject = Entity(type, instance)

    # Regola corrispondente
    rule =  Rule([UnaryPredicate(verb)])

    # Regole del tipo \ yes :- drug_approved("Epinephrine") \
    # Fa return come lista per generalità
    return [ rule.asp_rule("yes", subject) ]


def do_does(type, instance, or_relation_rules : list[Rule]):
    subject = Entity(type, instance)

    asp_rules = []

    for rule in or_relation_rules:
        TermsDictionary().reset_type_counter()
        asp_rules.append(rule.asp_rule("yes", subject))

    return asp_rules

# Query del tipo what_be_genes(GN1) :- ... o which_genes(GN1) :- ...
def type_query(subject : Entity, asp_head, rules : list[Rule]):
    asp_rules = []

    for rule in rules:
        TermsDictionary().reset_type_counter()
        asp_rules.append( rule.asp_rule(asp_head, subject))

    return asp_rules

def what_type(type, rules : list[Rule]):
    subject = Entity(type)
    asp_head = f"what_be_{subject.type}({subject.argument()})"

    return type_query(subject, asp_head, rules)

# Questa viene tradotta come what_be_side-effects(SE1) :- drug_side-effect(DRG1, SE1), ...
# dove DRG1 viene usata come soggetto per i restanti predicati
# Da qui la distinzione tra querySubject (cosa stiamo chiedendo) e ruleSubject (chi ci permette di trovarlo)
def what_of_relation(of_relation : OfRelaltion, or_relation : list[Rule]):
    of_relation.setWhat(True)

    querySubject = Entity(of_relation.noun)
    ruleSubject = of_relation.object

    asp_head = f"what_be_{querySubject.type}({ querySubject.argument() })"

    asp_rules = []

    # Aggiungiamo il predicato objType_noun(obj.argument(), noun.argument()) (sarebbe drug_side-effect(DRG1, SE1))
    newPredicate = SubjectObjectPredicate(querySubject, True)

    for rule in or_relation:
        TermsDictionary().reset_type_counter()

        rule.insert_predicate(newPredicate)
        asp_rules.append( rule.asp_rule(asp_head, ruleSubject) )

    return asp_rules


def what(asp_rules : list[str]):
    return asp_rules


def which(type, rules : list[Rule]):
    subject = Entity(type)
    asp_head = f"which_{subject.type}({subject.argument()})"

    return type_query(subject, asp_head, rules)


# Ogni predicate è o un tipo terminale, nel caso di regole con un solo predicato nel corpo,
# oppure un PredicateComposite nel caso di più AND
def or_relation(rule_predicates : list[Predicate]):
    if not isinstance(rule_predicates, list):
        rule_predicates = [rule_predicates]

    rules = []

    for predicate in rule_predicates:
        rules.append(Rule(predicate))

    return rules

def or_relation_concat(*args): 
    return list(args)

def and_relation(predicate : Predicate):
    return predicate

# Trasformiamo tutto in un PredicateComposite, più facile da gestire
def and_relation_concat(*args): 
    res = PredicateComposite()
    for arg in args:
        res.addPredicate(arg)
    return res

def predicate_relation(predicate : Predicate):
    return predicate
    
def active_relation_existence(verb, type, instance):
    # TODO: CONTROLLO COLLEGAMENTO TRA VERB E SUBJECT (oh merda)

    object = Entity(type, instance)

    return SubjectObjectPredicate(object, True)


def active_unary_relation(verb):
    return UnaryPredicate(verb)

# Producono due predicati, subType_nounType(SUB, N), objType_noun(obj_instance, N)
# Noun è sempre l'oggetto di un SubjectObjectPredicate, e nel secondo predicato object fa da soggetto
# Queste sono l'equivalente di frasi tipo "What are the drugs that alleviate the symptoms of the disease Asthma"
# dove la traduzione è drug_symptom(DRG1,SYM1), disease_symptom("Asthma",SYM1), e possiamo vedere la struttura che dicevo.
def active_of_relation_instance(verb, of_relation_instance : OfRelaltion):
    noun = of_relation_instance.noun
    object = of_relation_instance.object

    subNounPredicate = SubjectObjectPredicate(noun, True)

    objNounPredicate = PreconfiguredSubjectObjectPredicate(noun, True)
    objNounPredicate.asp_predicate(object) # Rendiamo object il soggetto preconfigurato del predicato

    return PredicateComposite().addPredicate(subNounPredicate).addPredicate(objNounPredicate)



def active_relation(predicate : Predicate):
    return predicate

def passive_relation_existence(verb, type, instance):
    object = Entity(type, instance)

    return SubjectObjectPredicate(object, False)

# Producono due predicati, nounType_subType(N, S), objType_noun(obj_instance, N)
def passive_of_relation_instance(verb, of_relation_instance):
    noun = of_relation_instance.noun
    object = of_relation_instance.object

    # Non cambia nulla dalla forma attiva, tranne che il true e false qui
    # TODO: CREA UNA FUNZIONE A PARTE; CHE è CODICE DUPLICATO!!
    nounSubPredicate = SubjectObjectPredicate(noun, False)

    objNounPredicate = PreconfiguredSubjectObjectPredicate(noun, True)
    objNounPredicate.asp_predicate(object) # Rendiamo object il soggetto preconfigurato del predicato

    return PredicateComposite().addPredicate(nounSubPredicate).addPredicate(objNounPredicate)


def passive_relation(predicate : Predicate):
    return predicate

def quantified_relation_operator(*args):
    items_dict = {'at least': '>=', 'at most': '<=', 'more than': '>', 'less than': '<', 'exactly': '='}
    item = ' '.join(args)
    return items_dict[item]

def active_quantified_relation_operator(*args):
    return quantified_relation_operator(*args)

def passive_quantified_relation_operator(*args):
    return quantified_relation_operator(*args)

def active_quantified_relation(*args):
    verb = args[0]
    operator = args[1]
    positive_number = args[2]
    obj_type = args[3]

    return QuantifiedPredicate(obj_type, operator, positive_number, True)

def passive_quantified_relation(*args):
    verb = args[0]
    operator = args[1]
    positive_number = args[2]
    obj_type = args[3]

    return QuantifiedPredicate(obj_type, operator, positive_number, False)
