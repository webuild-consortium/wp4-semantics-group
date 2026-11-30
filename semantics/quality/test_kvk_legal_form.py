"""Regression checks for the reviewed branches of the Dutch register projection."""
from pathlib import Path
import unittest

from rdflib import Graph, Literal, Namespace

from check import W

PROFILE = Path(__file__).resolve().parents[1] / "application_profile/KVK"
EX = Namespace("https://example.org/kvk/")


class KvkLegalFormTests(unittest.TestCase):
    def setUp(self):
        self.data = Graph().parse(PROFILE / "legal-forms.ttl").parse(PROFILE / "example.ttl")
        self.query = (PROFILE / "person-legal-form.rq").read_text()

    def forms(self):
        return set(self.data.query(self.query).graph.subject_objects(W.personLegalForm))

    def test_meanings_of_owner_mandatary_estate_and_company(self):
        retained = {(EX.binkHolding, Literal("Besloten Vennootschap")),
                    (EX.undividedEstate, Literal("Eenmanszaak met meerdere eigenaren"))}
        self.assertEqual(self.forms(), retained | {(EX.piet, Literal("Eenmanszaak"))})
        self.data.remove((EX.piet, W.ownsSocietalActivity, EX.activities))
        self.assertEqual(self.forms(), retained)

    def test_newly_reported_text_overrides_a_list_entry_and_can_stand_alone(self):
        reported = Literal("Ambachtsheerlijkheid")
        self.data.add((EX.binkHolding, W.newlyReportedLegalForm, reported))
        expected = {(EX.piet, Literal("Eenmanszaak")), (EX.binkHolding, reported),
                    (EX.undividedEstate, Literal("Eenmanszaak met meerdere eigenaren"))}
        self.assertEqual(self.forms(), expected)
        self.data.remove((EX.binkHolding, W.hasLegalForm, None))
        self.assertEqual(self.forms(), expected)
