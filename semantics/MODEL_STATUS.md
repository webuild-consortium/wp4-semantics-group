# Current semantic model decisions

Consolidated on 23 November 2026 from the discussion with Bart. This is the current local draft and distinguishes implemented meanings from open mappings. The [working guide](PROTEGE_GITHUB.md) records authoring conventions and historical validation. The [traceability register](USE_CASE_TRACEABILITY.md) records use-case rationale. Approval of the resulting revision by both modellers remains required before merging.

## Working ontology and dependencies

Open [model/webuild.ttl](model/webuild.ttl), ontology IRI `https://w3id.org/ebwv/semantic-model`, term namespace `https://w3id.org/ebwv/semantic-model#` (`ebwsm:`). Existing published EBWV IRIs retain their original namespace when reused; the full EBWV vocabulary is not imported.

The catalogue resolves the unchanged, checksum-pinned PROV-O core (2013-04-30, approved two-annotation correction) and the Dublin Core and FOAF class modules. Their original sources and exact transformations are recorded in [imports/manifest.json](imports/manifest.json). Importing them does not itself align their classes with WEBUILD classes. Archived models and the selected local General Authorisation Model remain source evidence rather than imported axioms.

### Work list for 26 November 2026

- [x] Import the [FOAF Agent class module](imports/foaf/README.md) approved by Bart on 26 November 2026. Its four FOAF classes and the equivalence with Dublin Core Agent are available in the central ontology.
- FOAF reuse is limited to that pinned projection. Review of the full source's dependencies on `schema:Person` and `skos:Concept` remains incomplete. See the [conditions of reuse](imports/foaf/README.md#conditions-of-reuse).
- [x] Adopt `ebwsm:Organization` under `ebwv:Agent` for the structured collective described in the [WEBUILD terminology](https://sanastot.suomi.fi/en/terminology/webuild/concept/organisation). Bart approved the class and its definition on 26 November 2026.
- [x] Use the published `ebwv:NaturalPerson` for a human being, independently of appointment or signature. Alignment with `prov:Person` remains open.
- [x] Adopt `ebwsm:MachineAgent` and `ebwsm:SoftwareAgent` directly under `ebwv:Agent`. A machine can run a separately represented software actor.
- [ ] Continue the class-by-class review of the Involvement diagram. Record each agreed decision before implementing it in `webuild.ttl`.
- [ ] Review the [LegalForm candidates and EU Member State inventory](#to-do-for-webuildttl-legalform-subclasses), starting with the Netherlands.

### Open modelling tasks

- [ ] Review sibling classes under each direct superclass in the central model. For each pair, record whether an individual may belong to both classes or whether membership is mutually exclusive. Declare the agreed exclusions in OWL and document permitted overlaps. Keep undecided pairs open.
- [x] Declare `ebwsm:MachineAgent`, `ebwsm:SoftwareAgent`, `ebwsm:Organization` and `ebwv:NaturalPerson` pairwise disjoint. This classifies four kinds of actors. Legal subject status can overlap with this classification.
- [x] Partition `ebwv:Agent` by legal subjectivity. The two disjoint classes are `ebwv:LegalEntity` and `ebwsm:NotLegalEntity`. A software agent whose legal status is unknown can remain unclassified as to either branch.
- [x] Adopt the FOAF exclusion between `foaf:Person` and `foaf:Organization` in the central model using a two-member `owl:AllDisjointClasses` list.
- [x] Declare `foaf:Person` and `foaf:Group` disjoint in WEBUILD. Piet and Noor are individual people and their group has its own identity.
- [x] Allow `foaf:Group` and `foaf:Organization` to overlap. A sports club with regular members, defined responsibilities and collective decision-making can have both types. The [HermiT check](quality/hermit/src/main/java/RolePatternChecks.java) tests both types on the same individual.
- [x] Allow `foaf:Group` and `ebwv:Agent` to overlap when the collective can act or is treated as acting in a process. A sports group organising a tournament qualifies. Piet and Noor can also be described as a group solely to identify the two individually appointed signatories. Their joint-signature rule requires both signatures and gives the group no appointment of its own.
- [x] Allow `foaf:Organization` and `ebwv:Agent` to overlap. Cloud 9 can have both types when it acts as Piet’s employer.
- [x] Assert both WEBUILD classifications for `ebwv:NaturalPerson`. The link to `ebwv:Agent` identifies Piet as a human actor directly. The link to `ebwv:LegalEntity` identifies him as a bearer of rights and obligations. His type also entails `foaf:Person` through the explicit FOAF alignment.
- [ ] For each proposed subdivision, identify its criterion and check whether the subclasses together cover the parent class. For organisation registration, the intended distinction is exhaustive at a given date. A registered organisation has at least one valid entry in a register recognised by the competent public authority. An unregistered organisation has zero such entries across all jurisdictions at that date. A structured volunteer group can qualify. Missing registration data leaves the classification unknown. WEBUILD describes the current situation. The organisation keeps its own registration history.

## Vocabulary issues to file after the Barcelona modelling workshop

When the central model needs a concept that is missing from the published vocabulary or differs in meaning from an existing term, use an `ebwsm:` IRI provisionally and record the vocabulary issue here immediately. Reuse the published `ebwv:` IRI when the intended meaning matches. Bart will raise the following proposals with the vocabulary maintainers after the Barcelona modelling workshop on 12–13 January 2027.

- [ ] **Model Economic Operator as a role and identify the actor who fulfils it.** The published `ebwv:EconomicOperator` describes a person or group acting in a commercial or professional capacity. The central model represents that capacity as `ebwsm:EconomicOperator`, a subclass of `ebwsm:Role`. A holder can act commercially in one context and in another capacity elsewhere. Each role fulfilment identifies who acts in that context. Authority to represent another party requires a separate basis. Article 3(4) of Commission proposal COM(2025) 838 final informs the meaning of the capacity. WEBUILD chose the role pattern. Ask the vocabulary maintainers to distinguish the role from its holder and review the effect on existing subclasses, property domains and ranges. For example, `ebwv:organisation` currently links a GLN to the actor registered as an economic operator. [Published vocabulary source](../docs/ebwv/vocabulary.ttl) · [Central model](model/webuild.ttl)
- [ ] **Add a general Organisation class to the published vocabulary.** Cloud 9 can be identified as Piet’s employer independently of whether it fulfils the Economic Operator role. Propose a class corresponding to `ebwsm:Organization` under `ebwv:Agent`, based on the terminology’s identifiable structure and shared purpose. The existing lower-case `ebwv:organisation` is a GLN property. Review its range alongside the Economic Operator proposal. [WEBUILD terminology](https://sanastot.suomi.fi/en/terminology/webuild/concept/organisation) · [Cloud 9 example](examples/employment_and_authorisation/Welding_Consumables_Involvement.puml)

- [ ] **Record the biological synonym for Natural Person.** Report the reuse of `ebwv:NaturalPerson` and its *Person* and *Persoon* alternative labels to the vocabulary maintainers. [Published vocabulary source](../docs/ebwv/vocabulary.ttl)

- [ ] **Add Machine Agent for a software-controlled physical actor.** Propose a vocabulary counterpart to `ebwsm:MachineAgent` under `ebwv:Agent`. A robot or autonomous vehicle may execute a process, while its controller software can be described separately. [Machine example](examples/agents/machine-software.ttl)

- [ ] **Add Software Agent for a running software instance that can act in a process.** Propose a vocabulary counterpart to `ebwsm:SoftwareAgent` under `ebwv:Agent`. The controller in a robot illustrates how software can be identified separately from the machine that runs it. [Machine and software example](examples/agents/machine-software.ttl)

- [ ] **Clarify the two meanings of Legal Person.** The published `ebwv:LegalPerson` describes an entity with rights and obligations. The central `ebwsm:LegalPerson` groups legal forms under which an organisation has legal personality in its jurisdiction. In the ownership example, Bink beheer BV is the entity and BV is its legal form. Ask the vocabulary maintainers how to distinguish the two meanings while preserving existing uses such as the superclass of `ebwv:Company` and the represented party in Authorised Signatories. [Published class](../docs/ebwv/vocabulary.html#LegalPerson) · [Ownership example](examples/ownership/ownership.ttl)

- [ ] **Align the Power of Attorney description with the Authorisation model.** Derive the authorisee from the assignment rule's involvement. Review the published description of a natural-person mandatee against the person and machine member paths and the position and organisation selectors. [Authorisation model](../Reference_Documents/Authorisation.PlantUML) · [Published term](../docs/ebwv/vocabulary.html#PowerOfAttorney)
- [ ] **Review Societal Activity for the vocabulary.** The agreed English name for KVK’s `MaatschappelijkeActiviteit` is *Societal Activity*. The KVK source covers the totality of activities carried out by a natural or non-natural person. The central model links the registered owner to the activity with `ebwsm:ownsSocietalActivity` and the activity to an optional enterprise with `ebwsm:manifestsAsEnterprise`. Review these terms and the two legal-form text properties with the vocabulary maintainers.

## Agents and machines

- On 26 November 2026 Bart approved the published `ebwv:Agent` as a subclass of `foaf:Agent` with the business definition “An agent is an entity that can perform actions or be treated as acting within a process.” The taxonomic definition names the superclass explicitly as `foaf:Agent` under the [definition convention](PROTEGE_GITHUB.md#definition-types). The central ontology attaches the decision to the subclass axiom using `ebwsm:rationale`. The imported FOAF equivalence also makes every WEBUILD Agent a Dublin Core Agent. The relationship to PROV Agent remains open. [Published class](../docs/ebwv/vocabulary.ttl) · [WEBUILD terminology](https://sanastot.suomi.fi/en/terminology/webuild/concept/concept-41).
- Responsibility-based actor restrictions use `prov:Agent` directly.
- `ebwsm:Organization` describes an organisation such as Cloud 9 through its identifiable structure and shared purpose. It inherits `foaf:Agent` and `dcterms:Agent` through `ebwv:Agent`. Organisation mappings to FOAF or PROV remain open. The current `Involvement.inOrganization` restriction still infers `prov:Organization` for its value and requires a separate modelling decision.
- Reuse imported `prov:Person`, `prov:Organization` and `prov:SoftwareAgent`. “Actor” in the discussion means Agent; it is not another class.
- `ebwv:Agent` is the sole direct named superclass of `ebwsm:MachineAgent`. PROV responsibility can be recorded for individual machines in context. It inherits `foaf:Agent` and `dcterms:Agent` through `ebwv:Agent`. The class describes a physical actor, such as a robot or autonomous vehicle, that can execute predetermined processes under software control.
- `ebwsm:runsSoftwareAgent` links a machine agent to the `ebwsm:SoftwareAgent` it runs. The target class is scoped to `ebwsm:MachineAgent`. It has no minimum count and does not identify hardware and software or infer delegation.
- The FOAF module preserves `foaf:Agent owl:equivalentClass dcterms:Agent`. FOAF Person, Group and Organization are subclasses of both in the inferred hierarchy. No PROV/Dublin Core Agent alignment is asserted.
- Being an Agent or Machine is not a mandate, legal personhood or permission to act.

See [Agent decisions](model/modelling_considerations/Agents_and_Machines.md), the [Agent diagram](model/Agents.PlantUML) and [machine/software example](examples/agents/machine-software.ttl).

## Human actor, legal classification and legal form

The direct named superclass of `ebwv:LegalPerson` is `ebwv:LegalEntity`. Through it, a legal person inherits `ebwv:Agent` and can act through an authorised representative. Bink beheer BV is the legal person. Its form, BV, is a value in the separate `ebwsm:LegalPerson` category.

For the KVK Gegevenscatalogus 3.0.4h mapping, use `ebwsm:hasLegalForm` for `Rechtspersoon.rechtsvorm`, with a value from `RechtsvormRechtspersoon`. The Dutch register derives `Persoon.persoonRechtsvorm` separately. Run the [Dutch projection](application_profile/KVK/person-legal-form.rq) over a single current registration snapshot and the [13 KVK enumeration values](application_profile/KVK/legal-forms.ttl). It derives `ebwsm:personLegalForm` for a registered natural-person owner, a registered undivided estate, or a legal person with a recorded form or newly reported text. Each run computes a fresh result. Other branches, including partnerships and foreign companies, require their own register mappings. The [example](application_profile/KVK/example.ttl) illustrates the input.

WEBUILD uses `ebwv:NaturalPerson` for the human being viewed both biologically and as a bearer of rights and obligations. It replaces the retired `ebwsm:Person`. Update older assertions such as `ex:piet a ebwsm:Person` to `ex:piet a ebwv:NaturalPerson` to preserve their inferences. The mapping to the imported `prov:Person` remains open.

The earlier local alternative label “Natural Person” on `prov:Person` is withdrawn in this consolidation. Its preferred label remains “Person”. WEBUILD reuses `ebwv:LegalEntity` (Dutch preferred label *Rechtssubject*) under `ebwv:Agent` for any agent capable of holding rights and duties, including parties outside the Dutch Handelsregister. KVK 3.0.4h uses this criterion in its definition of `Persoon`. Registration, ownership and holding an appointment are unnecessary for membership of the WEBUILD class. The central model includes the published `ebwv:NaturalPerson` and `ebwv:LegalPerson` subclasses. WEBUILD places `ebwv:NaturalPerson` under `foaf:Person`. This axiom applies wherever the WEBUILD ontology is used. Other ontologies may define their own subclasses of `foaf:Person`. A person such as Piet may belong to classes from several ontologies. WEBUILD leaves the wider FOAF class open. FOAF covers fictional people as well, so the reverse implication would confer legal capacity on fictional characters.

The expression “legal persons/legal subjects” used during the discussion was imprecise: those are not interchangeable categories. In the Dutch discussion distinguish *natuurlijk persoon*, *rechtspersoon*, *rechtssubject*, *rechtspersoonlijkheid* and *rechtsvorm*. Do not infer an OWL hierarchy from that wording alone.

WEBUILD uses *Person* (English) and *Persoon* (Dutch) as alternative labels for `ebwv:LegalEntity` in the legal sense of a bearer of rights and obligations. Each label carries a rationale and source on its annotation axiom. Piet and Bink beheer BV both fall within this legal sense. The same labels on `ebwv:NaturalPerson` denote a human being in the biological sense.

`ebwsm:LegalForm` is now a class of classification values such as BV and sole proprietorship. It is disjoint with `prov:Agent`: the classification BV is not the concrete company Bink beheer BV. `hasLegalForm` links an organisation to such a value. The asserted all-values restrictions on `ebwsm:Organization`, `ebwv:LegalPerson` and `prov:Organization` type each supplied value as `ebwsm:LegalForm`. There is no universal obligation to supply a legal form, no maximum count, and the link alone gives no more specific type than LegalForm to its value. Code-list selection, jurisdiction, versioning and historical forms remain open.

An enterprise operated as a sole proprietorship can be represented organisationally without thereby making that organisation a natural person or granting it separate legal personality. Whether an organisational enterprise and a company/legal subject are separate individuals in a particular dataset depends on what each individual denotes; the diagram does not settle every entity-resolution question.

### To do for `webuild.ttl`: LegalForm subclasses

- [ ] When reviewing *eenmanszaak*, determine whether an enterprise operated by a sole proprietor with employees qualifies as an `ebwsm:Organization`. Distinguish the owner, the enterprise and the legal-form value. Assess whether employing staff is sufficient under the WEBUILD definition.

- [x] On 27 November 2026 Bart approved `ebwsm:LegalPerson` under `ebwsm:LegalForm` for forms under which the organisation has legal personality. The scope of each national subclass depends on the applicable jurisdiction. [Dutch legal forms](https://business.gov.nl/running-your-business/legal-forms-and-governance/choose-a-legal-structure/)
- [x] KVK `NatuurlijkPersoon` identifies a human being. A registration of this type supports typing that individual as `ebwv:NaturalPerson`. The register derives the legal-form value *Eenmanszaak* from ownership of a societal activity.
The legal-form categories apply across jurisdictions. The Dutch catalogue supplies the initial examples. A legal person’s jurisdiction of constitution identifies the governing jurisdiction and its country. A shared form such as SE can occur in several countries. The predicate for this relationship remains to be agreed.

- [x] Approved hierarchy illustrated by Dutch register data. The three branches directly under `ebwsm:LegalForm` are *Eenmanszaak*, forms of a partnership (*RechtsvormSamenwerkingsverband*), and forms of a legal person (`ebwsm:LegalPerson`). The partnership branch contains VOF, Maatschap, Commanditaire Vennootschap and Rederij. On the legal-person branch, group BV, NV and SE under *Kapitaalvennootschap*. Place *Kerkgenootschap* alongside that category and *Publiekrechtelijke Rechtspersoon*. Under the latter, represent *Gemeente*, *Provincie*, *Waterschap* and *De Staat (Ministerie)* as classes of legal forms. KVK 3.0.4h supplies those four names in `RechtsvormPubliekrechtelijk`. The ordinary *Eenmanszaak* registration is derived through the natural person's ownership of a societal activity.
- [x] Reuse `ebwv:LegalEntity` under `ebwv:Agent` with the Dutch label *Rechtssubject*. The KVK mapping remains subject to separate review.
- [ ] Then inventory legal forms for each EU Member State using national legal or register sources. Start with the Dutch candidates BV, NV, *kerkgenootschap*, *eenmanszaak*, *rijksoverheid* and VOF. For each entry, record the official national term and source, verify what it denotes and review its proposed classification.

## Roles, fulfilment and PROV qualification

| Class | Scope |
| --- | --- |
| `prov:Role` | Function of an Entity or Agent with respect to an Activity, within a qualified provenance relation such as Usage, Generation or Association. |
| `ebwsm:Role` | A context-dependent capacity in an activity, event, relationship or situation, including legal/economic and ownership relationships. |
| `ebwsm:RoleFulfillment` | A particular entity fulfilling a particular contextual role during one continuous interval. |

No subclass, equivalence or disjointness mapping between the Role classes is asserted. The same applies to RoleFulfillment versus `prov:Association`. The direct reuse of PROV Agent does not change this boundary.

The role holds its setting through `hasContext`. A fulfilment has exactly one `hasPlayer`, one `fulfillsRole` and one `hasPeriod`, with the interval represented by `dcterms:PeriodOfTime`. These are OWL constraints, not requirements for explicitly supplied triples. Unknown dates, temporal evaluation, repeated fulfilments, identity/deduplication and profile completeness remain separate matters. Generic players need not be Agents.

The implemented role subclasses EconomicOperator, PublicSectorBody, EnterpriseOwner and Shareholder require Agent players through role-scoped inverse restrictions. This is necessary typing, not a complete legal eligibility rule. Roles need not have a current player and are not declared disjoint or exhaustive.

The first two role meanings are informed by the version-specific Commission proposal COM(2025) 838 final, Article 3(4) and (5). PublicSectorBody distinguishes contextual legal capacity from institutional status: not every public institution requires a temporary mandate. Their extension IRIs do not redefine the existing actor-oriented EBWV terms. See [the reasoning and Involvement review](model/modelling_considerations/Actor_Roles_and_Involvement.md).

## Enterprise ownership, shareholding and the two examples

An ownership role relates a player to the concrete enterprise or other specified subject matter, not to its legal-form value. The role's context points to the relevant enterprise/company in these examples. Its player may be a concrete organisation as well as a human, where the applicable legal requirements are met. “Only a BV may be an owner” is not a valid general eligibility rule: a concrete BV is a legal subject; BV as a classification cannot play the role.

- `EnterpriseOwner` means the party to whom the enterprise belongs in the applicable legal/registration setting. It is deliberately narrower than a universal Owner class for every organisation or asset.
- `Shareholder` means holding shares in the contextual company. It does not automatically give direct ownership of that company's assets or equate the holder with the party to whom the enterprise belongs.
- No subclass/equivalence/disjointness bridge between these role classes is asserted. They must be selected according to the relationship actually described.
- Do not assert that every organisation has an owner, or infer ownership of a public organisation from institutional status, membership, governance or representation.
- Apply future eligibility restrictions to the appropriate role/fulfilment classes. Keep generic `hasPlayer` open and do not use global domains/ranges to turn every Agent into an eligible owner.

The [simple PlantUML examples](examples/ownership/Organization_LegalForm_Ownership.PlantUML) abbreviate the role pattern on arrows. The [RDF example](examples/ownership/ownership.ttl) expands it into actual roles, fulfilments and periods:

| Example | Organisation | Legal form | Role players |
| --- | --- | --- | --- |
| Fietsenservice Jansen | Organisational enterprise | Sole proprietorship with multiple owners in an undivided estate | Two distinct sons, each with a co-owner/EnterpriseOwner fulfilment. No single-owner maximum is imposed. |
| Braindex | Organisation/company | BV | Bink beheer BV fulfils a Shareholder role towards Braindex. Bink beheer BV is also an organisation with the same legal-form value BV. |

These are Bart's conceptual examples, not verified real-world register statements. No dates, percentages, assets or undocumented family details are asserted.

The legal review found that Article 10 Handelsregisterwet distinguishes the enterprise from the party to whom it belongs, including a third category that is neither natural nor legal person. KVK explicitly supports a sole-proprietorship-with-multiple-owners case for an undivided estate after inheritance. Its ordinary one-owner guidance must not be made an exception-free axiom. Having employees is independent of that ownership count. This does not establish that every public organisation has an external owner.

Reviewed sources:

- [Handelsregisterwet 2007, Articles 5, 9, 10 and 12, national text supplied to EUR-Lex](https://eur-lex.europa.eu/legal-content/NL/TXT/PDF/?uri=NIM:202604833), snapshot bearing a June 2026 retrieval date, reviewed during this discussion on 23 November 2026.
- [BW Boek 2, Articles 1, 3, 5 and 175, national text supplied to EUR-Lex](https://eur-lex.europa.eu/legal-content/NL/TXT/PDF/?uri=CELEX:72019L1151NLD_202604827), snapshot bearing a 30 June 2026 retrieval date, reviewed during this discussion on 23 November 2026. These sources were reviewed for the cited distinctions, not to certify every subsequent legislative amendment.
- [Directive (EU) 2017/1132, consolidated text of 12 August 2022](https://eur-lex.europa.eu/legal-content/NL/TXT/?uri=CELEX:02017L1132-20220812), Article 13, Article 13 octies and Annex II: concrete company forms and the persons involved are different concepts. [TFEU Article 54](https://eur-lex.europa.eu/legal-content/NL/TXT/?uri=CELEX:12012E054) likewise distinguishes companies and natural persons for establishment rights.
- [KVK Gegevenscatalogus 3.0.4h, April 2022, page 9](https://production-site-nl.kvk.bloomreach.cloud/binaries/content/assets/kvkwebsite-nl/categorie/producten-bestellen/gegevenscatalogus.pdf#page=9), [KVK Form 12](https://www.kvk.nl/over-het-handelsregister/formulier-12-inschrijving-overige-functionarissen//) and [KVK API test scenarios](https://developers.kvk.nl/documentation/testing/swagger-vestigingen-api): the inherited co-ownership case.
- [KVK: sole-proprietorship staffing](https://www.kvk.nl/personeel/als-eenmanszaak-personeel-aannemen-dit-moet-je-weten/) and [KVK: extract contents](https://www.kvk.nl/producten-bestellen/wat-staat-er-op-een-uittreksel/): roles, enterprise, legal subject and staff must not be collapsed.

## Involvement

On 24 November 2026 Bart approved the general definition of Involvement and requested its attributes and relations in the central model. The first application is the [General Authorisation Model](../Reference_Documents/Authorisation.PlantUML), specifically the Involvement class and note, the AssignmentRule counting note and the four incoming associations. Appointments and remuneration illustrate its broader scope. The class stands on its own. A designation can apply before any action occurs and can cover successive role holders.

Power of Attorney is derived from the [General Authorisation Model](../Reference_Documents/Authorisation.PlantUML), the governing source for this model. The published vocabulary comment about a natural-person mandatee does not establish an eligibility restriction here. In a power of attorney, Principal and Attorney name capacities within the arrangement. CEO and director identify organisational roles. The organisation is the concrete `prov:Organization`; EconomicOperator describes a capacity an actor may fulfil. The member is a `prov:Agent`, allowing organisations as well as the diagram's Person and Machine. The existing EBWV member property describes membership and has an EconomicOperator range. The extension therefore uses its own member relation. Temporal coverage uses the published Dublin Core property as an OWL object property with a class-specific period target.

The four incoming properties retain the meanings and directions of the diagram. Source-class axioms and rule operators await the review of those classes. The diagram marks name, temporal coverage and organisation with an asterisk. Its organisation association permits zero or one, and the note requires both organisation and role when the member is omitted. These authorisation-specific supply requirements and cardinalities remain open for profile review. Role-holder resolution and authority checks also remain open. See the [term mappings](USE_CASE_TRACEABILITY.md). Both modellers must approve the reviewed revision before merge.

## Used versus Usage

`prov:used` is the direct Activity-to-Entity property. `prov:Usage` is a qualified influence/event class. The imported property-chain axiom states:

```turtle
prov:used owl:propertyChainAxiom (prov:qualifiedUsage prov:entity) .
```

An Activity linked by qualifiedUsage to a Usage linked by entity to an Entity therefore entails the direct used relation. The reverse inference does not create a Usage individual. The `qualifiedForm`/`unqualifiedForm` annotations document the correspondence but are not that inference mechanism. The [full core diagram](model/PROV_O.PlantUML) omits property-chain axioms; the [pinned RDF source](imports/prov-o/prov-o-20130430.ttl) supplies them.

## Validation of this consolidation

The full suite passed on 23 November 2026: 45 checker/dependency regression tests, structural/editorial checks on the 180-triple authored graph, both unchanged checksum-pinned dependencies, OWL 2 DL conformance, consistency and no unsatisfiable named classes across the complete three-document model. All 37 actor/role HermiT controls passed, including co-ownership, classification-versus-Agent separation, legal-form target inference, ownership/shareholding separation and the absence of unapproved PROV Role/Association mappings. The same reasoner and controls also passed with all three synthetic RDF example graphs loaded together. All six unchanged SHACL examples returned their expected outcomes. The three updated Agent/ownership diagrams rendered successfully and were visually inspected. Legal eligibility, date evaluation and completeness rules remain outside these checks. Historic counts in the working guide remain evidence of earlier revisions, not the current graph size.
