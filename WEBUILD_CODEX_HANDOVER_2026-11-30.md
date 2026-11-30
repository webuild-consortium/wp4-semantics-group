# WEBUILD semantic model handover, 30 November 2026

Resume the disjointness review on `codex/webuild-model-next`. Start with the two named subclasses of `ebwv:LegalEntity`. The branch checkpoint includes this document, the central ontology, the KVK profile and the validation changes. The preceding commit was `8fa1cbc`. To identify this checkpoint from a later checkout, run `git log -1 --diff-filter=A --format=%H -- WEBUILD_CODEX_HANDOVER_2026-11-30.md`. Check the current branch and worktree before editing.

## Actor classification and legal subjectivity

| Question | Decision in the ontology |
| --- | --- |
| What can act in a WEBUILD process? | `ebwv:Agent` covers entities that can act or be treated as acting. It specialises `foaf:Agent`, which the pinned FOAF module equates with `dcterms:Agent`. A dossier mentioning a party gives no basis by itself for attributing responsibility for an activity to that party through PROV. |
| Which kinds of actor exclude each other? | A single `owl:AllDisjointClasses` list makes `ebwsm:MachineAgent`, `ebwsm:SoftwareAgent`, `ebwsm:Organization` and `ebwv:NaturalPerson` pairwise disjoint. Coverage of all agents by these four classes has not been asserted. |
| Which agents can bear rights and obligations? | `ebwv:LegalEntity` and `ebwsm:NotLegalEntity` partition `ebwv:Agent`. The latter is equivalent to `ebwv:Agent and (not ebwv:LegalEntity)`. A separate disjointness list records the exclusion. Missing legal-status information leaves the applicable branch unknown. |
| How is Piet classified? | `ebwv:NaturalPerson` has explicit superclasses `ebwv:Agent`, `ebwv:LegalEntity` and `foaf:Person`. The first link lets a reader use the actor hierarchy without traversing the legal branch. HermiT returns `ebwv:LegalEntity` and `foaf:Person` as the most specific named parents. The rationale is attached to the explicit Agent subclass axiom. The former local class `ebwsm:Person` has been retired. |
| How is Bink beheer BV classified? | The concrete company can be both `ebwsm:Organization` and `ebwv:LegalPerson`. The latter has `ebwv:LegalEntity` as its direct named parent and inherits `ebwv:Agent`. The Dutch form BV belongs to the separate legal-form category `ebwsm:LegalPerson`. |
| What does joint signing imply? | Piet and Noor each hold an appointment. The rule requires both signatures. A `foaf:Group` can identify the two people together without acquiring an appointment. FOAF Person is disjoint with both Group and Organization. A group and an organisation may overlap. |

Use the [central ontology](semantics/model/webuild.ttl), [asserted Agent diagram](semantics/model/Agents.svg), [decision register](semantics/MODEL_STATUS.md) and [use-case traceability](semantics/USE_CASE_TRACEABILITY.md). The [historical handover](WEBUILD_CODEX_HANDOVER_2026-11-26.md) preserves the full FOAF experiment. The current import is the [reviewed class module](semantics/imports/foaf/README.md). Review of its upstream dependencies on `schema:Person` and `skos:Concept` remains incomplete.

## KVK and authorisation

Base register terminology on KVK Gegevenscatalogus 3.0.4h. The catalogue is available in the local KVK input folder under `EWC/Input/KVK/Gegevenscatalogus`. The [KVK example](semantics/application_profile/KVK/example.ttl) distinguishes a party that owns a societal activity from the enterprise through which that activity manifests. The model uses `ownsSocietalActivity`, `manifestsAsEnterprise` and `hasLegalForm`. The [SPARQL derivation](semantics/application_profile/KVK/person-legal-form.rq) returns `personLegalForm` for the covered Dutch registration cases using the [versioned form list](semantics/application_profile/KVK/legal-forms.ttl).

The [General Authorisation Model](Reference_Documents/Authorisation.PlantUML) governs mandate modelling. Power of Attorney is derived from it. Resume the Involvement review separately. Keep the vocabulary proposals on the [Barcelona backlog](semantics/MODEL_STATUS.md#vocabulary-issues-to-file-after-the-barcelona-modelling-workshop) for follow-up after the workshop on 12–13 January 2027.

## Next decision

**Can one individual be both an `ebwv:NaturalPerson` and an `ebwv:LegalPerson` in WEBUILD, or should these two classes be declared disjoint?** Compare Piet with the BV he represents. Consider disjointness alone. Whether these two classes exhaust all possible legal subjects is a separate question. Later items include registration status, the classification of a sole proprietorship with staff, and jurisdiction-specific legal forms.

Discuss one question at a time in Dutch and obtain agreement before editing the ontology. Record exclusions with `owl:AllDisjointClasses`, and annotate cross-namespace subclass axioms with `ebwsm:rationale`. Follow the [working guide](semantics/PROTEGE_GITHUB.md) for labels, definitions and review. After an ontology change, copy the verified Turtle file to the sibling project folder `../05. WEBUILD_Semantics/WEBUILD/webuild.ttl` and compare the files byte for byte. Both modellers review the revision before merge.

## Verification

Run the automated checks from the repository root.

```sh
.local/quality-venv/bin/python -B semantics/quality/run.py
```

At this checkpoint HermiT reported a consistent ontology with every named class satisfiable across the four ontology documents. All 74 actor and role controls passed, also with the three synthetic example graphs loaded. All six Authorised Signatories SHACL examples gave their expected outcomes.

## Opening prompt for the next chat

> Lees WEBUILD_CODEX_HANDOVER_2026-11-30.md in de projectroot. Controleer branch en werkmap. Bespreek of ebwv:NaturalPerson en ebwv:LegalPerson disjunct horen te zijn. Toets dat aan Piet en de BV die hij vertegenwoordigt. Geef je aanbeveling en stel één concrete modelvraag. Wacht op mijn akkoord voordat je bestanden wijzigt.
