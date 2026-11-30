# WEBUILD semantic model — handover to Codex

For current decisions and the next model question, use the [30 November handover](WEBUILD_CODEX_HANDOVER_2026-11-30.md). The notes below describe the earlier checkpoint.

**26 November 2026. Resume with the meaning of Agent.** The full FOAF import has already been tested. Bart has not yet decided which Agent concept should cover a party mentioned in a case solely because the case concerns it.

## Starting point

The working branch is `codex/webuild-model-next`. PR #73 merged `main` into that branch at `36dd914`, including the CODEOWNERS change from PR #70. Bart then pushed `9d68209`, *Model involvement and add employment and authorisation examples*. The local and GitHub working branches were verified at that commit. The working tree was clean before this handover was written. The handover itself is a new local file. Check current Git status in the new session. [Repository and checkpoint](https://github.com/webuild-consortium/wp4-semantics-group/commit/9d68209a3609c405fc58a0df3328473cffb32570)

The original suite passed on the contents committed in `9d68209`: 45 regression tests, structural and editorial checks, HermiT consistency and satisfiability checks, 37 actor/role controls, and all six SHACL examples with their expected outcomes. Run the project suite before pushing relevant changes:

```sh
.local/quality-venv/bin/python -B semantics/quality/run.py
```

## First decision — what qualifies as an Agent?

| Candidate | Evidence for the review |
| --- | --- |
| `ebwv:Agent` | The published WEBUILD vocabulary declares a stable RDFS class and links it to the terminology. Its Turtle declaration gives no superclass or definition, and its IRI is not used as a domain or range in that file. The terminology describes potential participants in business or legal processes. Check both the vocabulary axioms and the terminology prose. |
| `prov:Agent` | The central model currently uses PROV's responsibility-based class and its Person, Organization and SoftwareAgent subclasses. The WEBUILD hardware class `ebwsm:Machine` is also a PROV Agent. A role or an agent classification alone does not grant authority. |
| `foaf:Agent` and `dcterms:Agent` | FOAF includes persons, groups, software and physical artefacts as examples. Its RDF explicitly declares equivalence to the Dublin Core Agent class. The active model currently has no equivalence between PROV Agent and Dublin Core Agent. |

Use Piet, the mandatary, and a party that is solely the subject of a dossier as the two test cases. Distinguish the general capacity to bear responsibility from responsibility for a specific act in that dossier. The previous recommendation was to retain `prov:Agent` provisionally. Bart has requested an evaluation including the published WEBUILD vocabulary before deciding any alignment.

Read [the central ontology](semantics/model/webuild.ttl), [the published vocabulary](docs/ebwv/vocabulary.ttl), [its YAML source](vocab/src/vocabulary.yml) and [the WEBUILD terminology entry](https://sanastot.suomi.fi/en/terminology/webuild/concept/concept-41). In particular, `ebwv:member` has an EconomicOperator range and applies to membership/onboarding, whereas `ebwsm:member` identifies a party in an involvement. The two namespaces carry distinct meanings.

## FOAF experiment — completed outside the repository

The official specification is FOAF 0.99, 14 January 2014, using the term namespace `http://xmlns.com/foaf/0.1/`. Two archived RDF/XML copies were byte-identical, with 631 RDF triples and SHA-256 `3d859b5d92a2c3d041545d014fa826f682ca06d056af8c7b31e32d930abf2bc5`. A direct byte comparison with the publisher’s file was unavailable. [Official specification](https://xmlns.com/foaf/spec/) · [Dated RDF/XML](https://xmlns.com/foaf/spec/20140114.rdf) · [FAIR-IMPACT copy](https://github.com/FAIR-IMPACT/MOD/blob/30c5411179e8b9caf8bb22ffdc7b96600fce71c7/resources/FOAF_20140114.rdf) · [Common Workflow Language copy](https://github.com/common-workflow-language/common-workflow-language/blob/98e95c4f90c8fc7eaf0e3ab6a423782ab6b6707c/v1.0/v1.0/foaf.rdf)

The temporary root imported FOAF alongside the pinned PROV-O and Dublin Core modules. All three imports resolved. The OWL 2 DL check then failed. Six FOAF datatype properties, including `foaf:mbox_sha1sum`, are also inverse-functional. OWLAPI also reported incompatible uses of `foaf:name` and undeclared external classes. HermiT consequently did not run on this combination, so there is no consistency verdict for it. FOAF has not been imported into the working ontology. After the Agent decision, evaluate which specific FOAF terms and axioms WEBUILD needs before proposing a module. The local experiment log was in `/tmp/webuild-foaf-test.c6EPnuGB/full.log` and may expire.

## Involvement — implemented model and later design

- **Committed draft.** `ebwsm:Involvement` describes actual or designated participation in an action or arrangement. It has `involvementCode`, string-valued `involvementName`, `dcterms:temporal`, `member`, `hasRole` and `inOrganization` targeting `prov:Organization`. Four incoming properties describe the authoriser, authorisee, entity concerned and supporting involvement.
- **Bart’s newer design.** The diagrams distinguish the kind of involvement, the party’s role within it, and the position held within an organisation. The employment example distinguishes Employment, Employee and Welder. In Bart’s edited welding example, Klaas is the Mandator and Production Supervisor, and Piet is the Mandatee and Welder. Both are at Cloud 9. Each has a separate involvement and period. Follow Bart’s edited diagram when creating further examples.
- **Modelling boundary.** `involvementType`, `CodeListReference`, `Position` and the revised role relations are candidates. Bart explicitly reverted an early addition. Review each candidate individually before editing the ontology.
- **Completeness.** In general, an organisation may be involved without a named member. In a complete authorisation, each involvement must identify a human or machine. Authorities may be prepared by position before issuance. The model describes the completed authorisation without prescribing an order of creation. A maximum member count remains open. Place supplied-data requirements in a separate SHACL profile.

Sources: [General Authorisation Model](Reference_Documents/Authorisation.PlantUML) · [Bart’s class diagram](semantics/examples/employment_and_authorisation/Application_and_Appointment_Bart.puml) · [employment individuals](semantics/examples/employment_and_authorisation/Application_and_Appointment_Bart_individuals.puml) · [welding individuals](semantics/examples/employment_and_authorisation/Welding_Consumables_Involvement.puml).

## Remaining work and decision rules

1. After the Agent decision, review possible WEBUILD Organisation, Person, Software Agent and Hardware Agent classes individually, including their overlap with existing classes and `ebwsm:Machine`.
2. Continue the Involvement candidates one at a time. The 25 Authorised Signatories candidates remain under review.
3. Review the proposed LegalForm subclasses *Natural Person*, *Legal Person* and *Not a Legal Person*. Verify from Dutch legal sources whether *natuurlijke persoon* denotes a human, a legal-form category, or both depending on context. Check the consequences of the existing disjointness between `ebwsm:LegalForm` and `prov:Agent` before proposing disjointness or subclass axioms. Then inventory legal forms per EU Member State, starting with the Dutch candidates BV, NV, kerkgenootschap, eenmanszaak, rijksoverheid and VOF.
4. Speak Dutch with Bart. Write repository material in English, use American English for new IRIs and British English labels tagged `en-GB`. Use class-level OWL restrictions for semantics. Record each approved decision and its source in English and maintain the separate use-case register. For ontology, pinned import or profile changes, record both modellers’ approvals of the reviewed revision before merging.

[Model status and backlog](semantics/MODEL_STATUS.md) · [Working guide](semantics/PROTEGE_GITHUB.md) · [Use-case traceability](semantics/USE_CASE_TRACEABILITY.md) · [Pinned imports](semantics/imports/manifest.json)

## Opening prompt for Codex

> Lees WEBUILD_CODEX_HANDOVER_2026-11-26.md in de projectroot en controleer de branch en werkmap. Hervat de Agent-evaluatie aan de hand van de centrale ontologie, de gepubliceerde ebwv:-vocabulaire én de WEBUILD-terminologie. Vergelijk ebwv:Agent, prov:Agent, foaf:Agent en dcterms:Agent met twee gevallen: Piet als aangewezen mandataris en een partij die uitsluitend het onderwerp van een dossier is. Gebruik de vastgelegde FOAF-testuitkomst. Geef je aanbeveling en stel mij één concrete modelvraag in het Nederlands. Wacht op mijn antwoord voordat je bestanden wijzigt.
