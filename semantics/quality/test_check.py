"""Behaviour checks for accepted models and common authoring mistakes."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from rdflib import BNode, Graph, Literal, URIRef
from rdflib.namespace import DCTERMS, OWL, RDF, RDFS, SKOS, XSD

from check import EBWV, ONTOLOGY, W, check_graph, load_model


class QualityChecks(unittest.TestCase):
    def setUp(self):
        self.g = Graph()
        self.g.add((ONTOLOGY, RDF.type, OWL.Ontology))
        for prop in (SKOS.prefLabel, SKOS.altLabel, DCTERMS.source,
                     W.taxonomicDefinition, W.legalDefinition, W.businessDefinition):
            self.g.add((prop, RDF.type, OWL.AnnotationProperty))
        for term, kind in ((W.taxonomicDefinition, OWL.AnnotationProperty),
                           (W.legalDefinition, OWL.AnnotationProperty),
                           (W.businessDefinition, OWL.AnnotationProperty),
                           (W.rationale, OWL.AnnotationProperty),
                           (W.Organization, OWL.Class),
                           (W.hasAddress, OWL.ObjectProperty),
                           (W.birthDate, OWL.DatatypeProperty)):
            self.g.add((term, RDF.type, kind))
            self.g.add((term, SKOS.prefLabel, Literal(str(term).split('#')[-1], lang='en-GB')))
            self.g.add((term, W.taxonomicDefinition, Literal('A base definition.', lang='en-GB')))

    def errors(self):
        return '\n'.join(check_graph(self.g)[0])

    def justify(self, child, parent):
        axiom = BNode()
        for prop, value in ((RDF.type, OWL.Axiom), (OWL.annotatedSource, child),
                            (OWL.annotatedProperty, RDFS.subClassOf), (OWL.annotatedTarget, parent),
                            (W.rationale, Literal('The narrower class meets the broader definition.'))):
            self.g.add((axiom, prop, value))
        return axiom

    def test_cross_namespace_rationale_must_match_each_asserted_axiom(self):
        child = EBWV.Agent
        parent = URIRef('http://xmlns.com/foaf/0.1/Agent')
        other = URIRef('http://purl.org/dc/terms/Agent')
        self.g.add((child, RDFS.subClassOf, parent))
        self.g.add((child, RDFS.subClassOf, other))
        self.g.add((child, W.rationale, Literal('Class annotation.')))
        self.justify(parent, child)
        self.assertEqual(2, self.errors().count('requires ebwsm:rationale'))
        self.justify(child, parent)
        self.assertIn(f'rdfs:subClassOf {other}:', self.errors())
        self.justify(child, other)
        self.assertEqual('', self.errors())

    def test_cross_namespace_rationale_needs_text_on_an_owl_subclass_axiom(self):
        child, parent = EBWV.Agent, URIRef('http://xmlns.com/foaf/0.1/Agent')
        self.g.add((child, RDFS.subClassOf, parent))
        axiom = self.justify(child, parent)
        for value in (Literal('  '), Literal(0), URIRef('https://example.org/reason')):
            with self.subTest(value=value):
                self.g.set((axiom, W.rationale, value))
                self.assertIn('requires ebwsm:rationale', self.errors())
        self.g.set((axiom, W.rationale, Literal('Acting in a process qualifies.', lang='en-GB')))
        self.g.set((axiom, OWL.annotatedProperty, OWL.equivalentClass))
        self.assertIn('requires ebwsm:rationale', self.errors())
        self.g.set((axiom, OWL.annotatedProperty, RDFS.subClassOf))
        self.g.remove((axiom, RDF.type, OWL.Axiom))
        self.assertIn('requires ebwsm:rationale', self.errors())

    def legal(self, text='Quoted definition.', lang='en-GB'):
        definition = Literal(text, lang=lang)
        self.g.add((W.Organization, W.legalDefinition, definition))
        ax = BNode()
        for p, v in ((RDF.type, OWL.Axiom), (OWL.annotatedSource, W.Organization),
                     (OWL.annotatedProperty, W.legalDefinition),
                     (OWL.annotatedTarget, definition),
                     (DCTERMS.source, URIRef('https://example.org/law/article/1'))):
            self.g.add((ax, p, v))
        return ax, definition

    def test_base_definitions_need_no_artificial_parent(self):
        self.assertEqual('', self.errors())

    def test_taxonomic_definition_qualifies_a_same_named_parent(self):
        namespace = 'https://example.org/actors/'
        self.g.bind('actors', URIRef(namespace))
        parent = URIRef(namespace + 'Organization')
        self.g.add((W.Organization, RDFS.subClassOf, parent))
        self.justify(W.Organization, parent)
        self.g.add((W.Organization, W.businessDefinition, Literal('An actors:Organization.')))
        for reference in ('organization', 'foaf:Organization', 'actors:Organizations',
                          'actors:Organization.Member'):
            with self.subTest(reference=reference):
                text = f'An organization is an {reference} with a registered address.'
                self.g.set((W.Organization, W.taxonomicDefinition, Literal(text)))
                self.assertIn('use a prefixed name', self.errors())
        self.g.set((W.Organization, W.taxonomicDefinition,
                    Literal('An organization is an actors:Organization with a registered address.')))
        self.assertEqual('', self.errors())
        self.g.set((W.Organization, W.taxonomicDefinition,
                    Literal('Only an actors:Organization with a registered address qualifies.')))
        self.assertEqual('', self.errors())

    def test_definition_word_order_is_flexible_but_the_parent_reference_is_required(self):
        self.g.add((W.Organization, RDFS.subClassOf, W.LegalBody))
        for text in ('Each organization has a registered address.',
                     'An organization is a group with an address.'):
            with self.subTest(text=text):
                self.g.set((W.Organization, W.taxonomicDefinition, Literal(text, lang='en-GB')))
                self.assertIn('must name its direct superclass', self.errors())
        self.g.set((W.Organization, W.taxonomicDefinition,
                    Literal('An organization is a legal body with an address.', lang='en-GB')))
        self.assertEqual(([], []), check_graph(self.g))
        self.g.set((W.Organization, W.taxonomicDefinition,
                    Literal('For a legal body to qualify, it must have a registered address.', lang='en-GB')))
        errors, warnings = check_graph(self.g)
        self.assertFalse(errors)
        self.assertTrue(any('alternative wording' in warning for warning in warnings))

    def test_owl_thing_and_anonymous_restriction_allow_a_base_definition(self):
        self.g.add((W.Organization, RDFS.subClassOf, OWL.Thing))
        self.justify(W.Organization, OWL.Thing)
        self.g.add((W.Organization, RDFS.subClassOf, BNode()))
        self.assertEqual('', self.errors())

    def test_same_named_superproperty_requires_its_prefix_in_each_definition(self):
        namespace = 'https://example.org/relations#'
        self.g.bind('rel', URIRef(namespace))
        self.g.add((W.hasAddress, RDFS.subPropertyOf, URIRef(namespace + 'hasAddress')))
        self.g.add((W.hasAddress, W.taxonomicDefinition, Literal('A specialisation of rel:hasAddress.')))
        # The other definition from setUp still omits the prefixed name.
        self.assertIn('must use a prefixed name', self.errors())
        self.g.remove((W.hasAddress, W.taxonomicDefinition, Literal('A base definition.', lang='en-GB')))
        self.assertEqual('', self.errors())

    def test_datatype_range_is_allowed_and_optional(self):
        self.g.add((W.birthDate, RDFS.range, XSD.date))
        self.assertEqual('', self.errors())

    def test_object_range_and_both_domains_are_rejected(self):
        self.g.add((W.hasAddress, RDFS.range, W.Organization))
        self.g.add((W.hasAddress, RDFS.domain, W.Organization))
        self.g.add((W.birthDate, RDFS.domain, W.Organization))
        self.assertEqual(3, len(check_graph(self.g)[0]))

    def test_missing_preferred_label_is_rejected(self):
        self.g.remove((W.Organization, SKOS.prefLabel, None))
        self.assertIn('exactly one en-GB', self.errors())

    def test_local_property_labels_start_with_lowercase_in_each_language(self):
        for term, predicate, language in ((W.hasAddress, SKOS.prefLabel, 'nl'),
                                          (W.birthDate, SKOS.altLabel, 'en-GB'),
                                          (W.rationale, SKOS.altLabel, 'nl'),
                                          (DCTERMS.temporal, SKOS.prefLabel, 'en-GB')):
            with self.subTest(term=term):
                if term == DCTERMS.temporal:
                    self.g.add((term, RDF.type, OWL.ObjectProperty))
                label = Literal('Example', lang=language)
                self.g.add((term, predicate, label))
                self.assertIn('property label must start with a lowercase letter', self.errors())
                self.g.remove((term, predicate, label))
                self.g.add((term, predicate, Literal('example', lang=language)))
                self.assertEqual('', self.errors())

    def test_duplicate_preferred_label_in_same_language_is_rejected(self):
        self.g.add((W.Organization, SKOS.prefLabel, Literal('Organisation', lang='en-gb')))
        self.assertIn('at most one preferred label', self.errors())

    def test_same_literal_cannot_be_preferred_and_alternative(self):
        label = self.g.value(W.Organization, SKOS.prefLabel)
        self.g.add((W.Organization, SKOS.altLabel, label))
        self.assertIn('both preferred and alternative', self.errors())

    def test_alternative_label_needs_language(self):
        self.g.add((W.Organization, SKOS.altLabel, Literal('Organisation')))
        self.assertIn('language-tagged', self.errors())

    def test_multiple_languages_and_synonyms_are_allowed(self):
        self.g.add((W.Organization, SKOS.prefLabel, Literal('Organisatie', lang='nl')))
        self.g.add((W.Organization, SKOS.altLabel, Literal('Organisation', lang='en-GB')))
        self.assertEqual('', self.errors())

    def test_missing_or_blank_required_definition_is_rejected(self):
        self.g.remove((W.Organization, W.taxonomicDefinition, None))
        self.assertIn('definition is required', self.errors())
        self.g.add((W.Organization, W.taxonomicDefinition, Literal('  ')))
        self.assertIn('non-empty definition text', self.errors())

    def test_optional_definitions_are_not_required_but_cannot_be_empty(self):
        self.g.add((W.Organization, W.businessDefinition, Literal('')))
        self.assertIn('non-empty definition text', self.errors())

    def test_legal_source_on_exact_assertion_passes(self):
        self.legal()
        self.assertEqual('', self.errors())

    def test_source_on_entity_does_not_satisfy_definition_requirement(self):
        ax, _ = self.legal()
        self.g.remove((ax, DCTERMS.source, None))
        self.g.add((W.Organization, DCTERMS.source, URIRef('https://example.org/law')))
        self.assertIn('lacks a source', self.errors())

    def test_one_source_does_not_cover_a_second_definition(self):
        self.legal()
        self.g.add((W.Organization, W.legalDefinition, Literal('Another definition.', lang='en-GB')))
        self.assertIn('lacks a source', self.errors())

    def test_language_mismatch_and_stale_source_are_rejected(self):
        ax, definition = self.legal()
        self.g.set((ax, OWL.annotatedTarget, Literal(str(definition), lang='nl')))
        self.assertIn('missing or changed legal definition', self.errors())
        self.assertIn('lacks a source', self.errors())

    def test_textual_citation_is_allowed_with_review_warning(self):
        ax, _ = self.legal()
        self.g.set((ax, DCTERMS.source, Literal('Example Regulation, Article 1')))
        errors, warnings = check_graph(self.g)
        self.assertFalse(errors)
        self.assertTrue(any('prefer an official article URI' in w for w in warnings))

    def test_empty_or_anonymous_source_is_rejected(self):
        ax, _ = self.legal()
        for source in (Literal(''), BNode()):
            with self.subTest(source=source):
                self.g.set((ax, DCTERMS.source, source))
                self.assertIn('lacks a source', self.errors())

    def test_iri_case_conventions(self):
        self.g.add((W.organization, RDF.type, OWL.Class))
        self.g.add((W.HasAddress, RDF.type, OWL.ObjectProperty))
        self.assertIn('UpperCamelCase', self.errors())
        self.assertIn('lowerCamelCase', self.errors())

    def test_reused_terms_do_not_require_our_editorial_annotations(self):
        self.g.add((URIRef('https://example.net/ExternalClass'), RDF.type, OWL.Class))
        self.assertEqual('', self.errors())

    def test_reviewed_ebwv_class_keeps_its_original_iri(self):
        self.g.add((EBWV.ReviewedActor, RDF.type, OWL.Class))
        with patch('check.REVIEWED_EBWV_DECLARATIONS', frozenset({EBWV.ReviewedActor})):
            self.assertEqual('', self.errors())

    def test_published_agent_is_accepted_as_a_top_level_class(self):
        self.g.add((EBWV.Agent, RDF.type, OWL.Class))
        self.g.add((EBWV.Agent, SKOS.prefLabel, Literal('Agent', lang='en-GB')))
        self.g.add((EBWV.Agent, W.taxonomicDefinition, Literal('A base definition.', lang='en-GB')))
        self.assertEqual('', self.errors())

    def test_unreviewed_ebwv_declaration_cannot_bypass_extension_rules(self):
        self.g.add((EBWV.NewRole, RDF.type, OWL.Class))
        self.assertIn('new terms belong in ebwsm', self.errors())

    def test_authored_annotations_on_reused_ebwv_class_are_checked(self):
        self.g.add((EBWV.ReviewedActor, RDF.type, OWL.Class))
        self.g.add((EBWV.ReviewedActor, W.taxonomicDefinition, Literal('An actor definition.', lang='en-GB')))
        with patch('check.REVIEWED_EBWV_DECLARATIONS', frozenset({EBWV.ReviewedActor})):
            self.assertIn('exactly one en-GB', self.errors())
            self.g.add((EBWV.ReviewedActor, SKOS.prefLabel, Literal('Actor', lang='en-GB')))
            self.assertEqual('', self.errors())

    def test_old_definition_property_namespace_is_rejected(self):
        self.g.add((EBWV.taxonomicDefinition, RDF.type, OWL.AnnotationProperty))
        self.g.add((EBWV.Agent, EBWV.taxonomicDefinition, Literal('Old annotation.')))
        self.assertIn('must use the ebwsm namespace', self.errors())

    def test_old_ontology_identity_is_not_the_extension_identity(self):
        self.g.remove((ONTOLOGY, RDF.type, OWL.Ontology))
        self.g.add((URIRef('https://w3id.org/ebwv'), RDF.type, OWL.Ontology))
        self.assertIn('ontology declaration', self.errors())

    def test_authored_property_axioms_on_ebwv_terms_are_not_exempt(self):
        self.g.add((EBWV.role, RDF.type, OWL.ObjectProperty))
        self.g.add((EBWV.role, RDFS.range, W.Role))
        self.assertIn('global rdfs:range', self.errors())

    def test_missing_ontology_or_annotation_declaration_fails(self):
        self.g.remove((ONTOLOGY, RDF.type, OWL.Ontology))
        self.g.remove((DCTERMS.source, RDF.type, OWL.AnnotationProperty))
        self.assertIn('ontology declaration', self.errors())
        self.assertIn('annotation property declaration', self.errors())

    def test_active_files_only_and_blank_nodes_are_separate(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'Archive').mkdir()
            (root / 'modelling_considerations').mkdir()
            (root / 'Archive/old.ttl').write_text('not Turtle')
            (root / 'modelling_considerations/old.ttl').write_text('not Turtle')
            fragment = '_:same <https://example.org/p> "value" .'
            (root / 'webuild.ttl').write_text(fragment)
            (root / 'module.ttl').write_text(fragment)
            graph, files = load_model(root)
            self.assertEqual(2, len(files))
            self.assertEqual(2, len(graph))

    def test_missing_or_invalid_active_file_fails(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            with self.assertRaises(ValueError):
                load_model(root)
            (root / 'webuild.ttl').write_text('not Turtle')
            with self.assertRaises(Exception):
                load_model(root)


if __name__ == '__main__':
    unittest.main()
