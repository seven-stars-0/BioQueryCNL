from CNLWizard.cnl_wizard_compiler import CnlWizardCompiler

from util.entity import Entity
from util.rule import Rule
from util.terms_dictionary import TermsDictionary

from predicate.predicate import Predicate
from predicate.unary_predicate import UnaryPredicate
from predicate.subject_object_predicate import SubjectObjectPredicate
from predicate.of_relation_predicate import OfRelaltion


##################################################################################

# PUNTO DI ACCESSO, CREDO CHE QUI DOVRESTI RESTITUIRE LE REGOLE PER INTERO
def start(query):
    raise NotImplementedError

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


def of_relation(noun, type):
    raise NotImplementedError


def of_relation_instance(of_relation, optional_the, instance):
    raise NotImplementedError


def and_connector(_):
    pass


def or_connector(_):
    pass


def optional_the(_):
    pass


def be(_):
    pass


def do(_):
    pass


def query(yes_no):
    raise NotImplementedError


def yes_no(asp_rules : list[str]):
    return asp_rules


def wh(asp_rules : list[str]):
    return asp_rules

# TODO: QUESTE DEVONO FARE RETURN DI UNA RULE
def is_are(be, type, instance, verb):
    subject = Entity(type, instance)

    # Regola corrispondente
    rule =  Rule([UnaryPredicate(verb)])

    # Regole del tipo \ yes :- drug_approved("Epinephrine") \
    # Fa return come lista per generalità
    return [ rule.asp_rule("yes", subject) ]


def do_does(_, type, instance, or_relation_rules : list[Rule]):
    subject = Entity(type, instance)

    asp_rules = []

    for rule in or_relation_rules:
        TermsDictionary().reset_type_counter()
        asp_rules.append(rule.asp_rule("yes", subject))

    return asp_rules


def what_type(be, type, instance, or_relation):
    raise NotImplementedError


def what_of_relation(be, of_relation, or_relation):
    raise NotImplementedError


def what_of_relation_instance(be, of_relation_instance, or_relation):
    raise NotImplementedError


def what(what_type):
    raise NotImplementedError


def which(type, or_relation):
    raise NotImplementedError


def or_relation(rule_predicates : list[list[Predicate]]):
    rules = []

    for predicates in rule_predicates:
        rules.append(Rule(predicates))

    return rules
    


def or_relation_concat(*args): 
    res = []
    for arg in args:
        if not isinstance(arg, list):
            arg = [arg]
        res += arg
    return res


def and_relation(predicates : list[Predicate]):
    return predicates


def and_relation_concat(*args): 
    res = []
    for arg in args:
        if not isinstance(arg, list):
            arg = [arg]
        res += arg
    return res


def predicate_relation(predicate : Predicate):
    return predicate


def active_relation_existence(verb, optional_the, type, instance):
    # TODO: CONTROLLO COLLEGAMENTO TRA VERB E SUBJECT (oh merda)

    object = Entity(type, instance)

    return SubjectObjectPredicate(object, True)


def active_unary_relation(be, verb):
    return UnaryPredicate(verb)


def active_of_relation_instance(be, verb, optional_the, of_relation_instance):
    raise NotImplementedError


def active_relation(active_relation_existence):
    raise NotImplementedError


def passive_relation_existence(_, verb, __, type, instance):
    object = Entity(type, instance)

    return SubjectObjectPredicate(object, False)


def passive_of_relation_instance(be, verb, optional_the, of_relation_instance):
    raise NotImplementedError


def passive_relation(passive_relation_existence):
    raise NotImplementedError


def active_quantified_relation_operator(*args):
    items_dict = {'at_least': '>=', 'at_most': '<=', 'more_than': '>', 'less_than': '<', 'exactly': '='}
    item = ' '.join(args)
    return items_dict[item]


def active_quantified_relation(*args):
    operator_index = 1
    operator = args[operator_index]
    args = list(args)
    args.pop(operator_index)
    return operator.join(map(str, args))


def passive_quantified_relation_operator(*args):
    items_dict = {'at_least': '>=', 'at_most': '<=', 'more_than': '>', 'less_than': '<', 'exactly': '='}
    item = ' '.join(args)
    return items_dict[item]


def passive_quantified_relation(*args):
    operator_index = 2
    operator = args[operator_index]
    args = list(args)
    args.pop(operator_index)
    return operator.join(map(str, args))


