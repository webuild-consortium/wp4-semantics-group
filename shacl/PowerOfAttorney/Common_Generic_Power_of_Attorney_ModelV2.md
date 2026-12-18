# Common Generic Power of Attorney Model

*First Working Proposal for Mapping to the General Authorisation Model*

## 1. Purpose

This document proposes a first common generic Power of Attorney (PoA) model that can be used as a neutral reference across different national legal systems and subsequently mapped to the WE BUILD General Authorisation Model (GAM). It is intended as a PoA-specific profile within the GAM, not as a model for authorisations in general.

The intention is not to define a harmonised European legal concept of Power of Attorney, nor to replace national PoA models.

The purpose is rather to identify the **minimum common semantic elements** that appear to be necessary to describe a PoA in an interoperable manner, while preserving:

- different national legal concepts of representation;

- different competent authorities and authentic sources;

- different formal requirements;

- different rules on delegation and substitution;

- and different legal effects under national law.

The proposed model should therefore be understood as a semantic and interoperability model for legally recognised Powers of Attorney. It does not create legal validity by itself and does not replace the requirements imposed by applicable EU or national law.

## 2. Core concept

A **Power of Attorney** can be generically understood as:

An authorisation granted by one or more persons or entities to another person or entity, enabling the latter to perform one or more acts on behalf of the represented person or entity, within a defined scope and subject to applicable rules, limitations and legal requirements.

A competent authority must intervene to verify the legality of the act. In this way, it can be evidenced by means of a QEAA or a Pub EAA.

This is to distinguish it from an authorization that does not require a competent authority, which can only be evidenced by means of a non-qualified EAA.

For interoperability purposes, the model should be capable of answering at least the following questions:

1.  **Who is represented?**

2.  **Who grants or establishes the authorisation?**

3.  **Who is authorised to act?**

4.  **What may that person do?**

5.  **Under which conditions or limitations?**

6.  **How must the authorised person act — alone or jointly?**

7.  **Can the authorisation be delegated or substituted?**

8.  **What is the legal basis of the authorisation?**

9.  **Which source or competent authority supports its existence and status?**

10. **For how long is it valid?**

11. **Has it been revoked, suspended or otherwise ceased to be effective?**

## 3. Main entities

### 3.1 Represented Entity

The person or entity on whose behalf the authorised person acts.

Possible types:

- Natural Person

- Legal Person

- Economic Operator

- Other legally recognised entity

Suggested concept:

**representedEntity**

This element should be independent from the person who technically creates or initiates the authorisation.

For example, where a company grants a PoA, the company is the **represented entity**, while the natural person acting for the company must have sufficient authority to grant that PoA.

### 3.2 Authoriser / Grantor

The person or persons who validly grant or establish the PoA.

Suggested concept:

**authoriser**

The model should allow:

- one authoriser;

- several authorisers;

- individual action;

- joint action.

Where the represented entity is a legal person, the authoriser may be one or more natural persons acting on behalf of that legal person (as legal representative PoR; or as voluntary representative PoA with power to delegate).

Therefore:

**representedEntity ≠ necessarily authoriser**

Example:

Company A  
→ represented entity

CEO / two directors acting jointly / attorney with power to delegate  
→ authoriser(s)

Attorney B  
→ authorised person

### 3.3 Authorised Person / Attorney

The person or entity receiving the authority to act.

Suggested concept:

**authorisedPerson / authorizee**

Possible types:

- Natural Person

- Legal Person

- Economic Operator

Depending on the relevant use case and legal system, future models may also need to accommodate technical agents or machine actors, although this should remain clearly distinguishable from legal representation by a natural or legal person.

## 4. Authority and scope

### 4.1 Scope

The **scope** defines what the authorised person is allowed to do.

The scope should be understood as the complete, constrained description of the authority rather than merely as a generic category.

A scope may therefore contain:

- permitted act or category of acts;

- object concerned;

- transaction type;

- account or asset concerned;

- maximum amount;

- geographic limitation;

- sector or service;

- relying party or category of relying parties;

- time limitation;

- other conditions.

Example:

- Generic scope type: manageFinancialAffairs

- Concrete constrained scope: authorised to execute payments from Account X, up to EUR 25,000 per transaction, until 31 December 2027.

The generic scope types can therefore act as reusable vocabulary elements, while the actual PoA contains the **fully constrained scope**.

## 5. Rules governing exercise of the PoA

A PoA should be able to contain rules determining **how the authority may be exercised**.

### 5.1 Authorisation Rule

Suggested concept:

**modeOfExercise** (formerly *authorisationRule*)

This defines how the authorisation itself is established or exercised.

Examples:

- individual / solo;

- joint;

- any one of a defined group;

- minimum number of persons;

- unanimous action.

### 5.2 Assignment / Joint Representation Rule

Suggested concept:

**assignmentRule**

This should allow the model to express joint representation requirements.

Examples:

- A may act alone.

- A and B must act jointly.

- Any two members of a board may act jointly.

- A may act together with either B or C.

This distinction is important because joint representation should not simply be represented as a textual limitation.

It should be **machine-interpretable**.

## 6. Delegation and substitution

Suggested concepts:

- **delegationAllowed**

and, where additional detail is required:

- **delegationRule**

The model should be capable of representing whether the authorised person may:

- subdelegate the authorisation; so now to there will be 2 authorised persons.

- allow a further authorised person to be appointed, where permitted by applicable law;

- partially delegate;

- delegate only certain scopes;

- delegate only once;

- not delegate at all.

At minimum: **delegationAllowed = yes / no**

However, where possible, the model should also support more granular delegation rules.

A fundamental principle should be:

A person cannot grant or further delegate greater authority than the authority that person validly holds.

Therefore, the PoA model should support an **authority chain** where necessary.

Example:

Company  
→ Director  
→ Attorney A  
→ Sub-attorney B

Each step should remain within the scope of the previous authority.

## 7. Legal basis

Suggested concept:

**legalBasis**

The PoA should identify the competent authority who control de legality of the authorisation and can be considered as authentic source from where to issue QEAA or Pub EA.

The legal basis should not necessarily be represented only as free text.

Where possible, it should include:

- type of legal basis;

- identifier/reference;

- date;

- issuing/formalising authority;

- jurisdiction;

- link or reference to the underlying source, where legally and technically possible.

This element is particularly relevant when mapping PoA to the GAM, as it allows the model to distinguish an authority with external legal effects from a purely internal or technical authorisation.

## 8. Authentic Source and Competent Authority

The model must identify a competentAuthority and should identify the relevant authenticSource where applicable:

- **authenticSource**

The source from which the existence, content or status of the authorisation may be verified.

- **competentAuthority**

The authority recognised under applicable national law as competent to formalise, register, certify or officially verify the PoA, as applicable. For this PoA profile, competentAuthority is a mandatory element, although the type of authority and its precise role may vary between Member States.

These concepts should remain separate.

Depending on the national legal system may be one or more tan one competent authority involved:

- the authority formalising the PoA; f.i notary, courts, Public Adminitration authority

- the registry where it is registered, if requested by national Law;

- the authentic/s source/es;

- and the issuer of the electronic attestation

may be the same actor or different actors.

Therefore, the model should not assume that a **business register is necessarily the authentic source** for all forms of representation.

## 9. Formal requirements

Suggested concept: **formalRequirement**

This is one area where further legal work may be useful.

The drawing up, amendment and revocation of PoA are subject under national law to specific formal requirements, for example:

- written form;

- qualified electronic signature;

- notarial intervention;

- registration;

- certification;

- specific consent requirements;

- presence or identification requirements.

The model does not necessarily need to execute or determine whether the legal requirement has been fulfilled.

However, it should be possible to record or reference the relevant requirement and, where appropriate, evidence that it has been fulfilled.

Possible elements:

- **requiredForm**

- **formSatisfied**

- **formalisingAuthority**

- **registrationRequired**

- **registrationReference**

This layer may be important to distinguish between technically similar authorisations that have different legal effects.

## 10. Validity

Suggested elements:

- **validFrom**

- **validUntil**

- **status**

Possible status values:

- active;

- revoked;

- expired;

- suspended;

The model should support status verification at the moment when the PoA is relied upon.

Where the PoA depends on an authentic source or issuer status service, the relying party should be able to perform the necessary verification.

## 11. Revocation

Suggested concepts:

- **revocable**

- **revocationStatus**

- **revocationSource**

- **revokedAt**

- **revocationReference**

The semantic model should indicate how the current status of the authorisation can be determined.

The model itself does not necessarily perform the revocation check.

Rather:

the model carries the necessary information, while the relying party must have the functionality to interpret the information and perform the relevant verification.

## 12. Restrictions and conditions

The PoA should support additional legal or factual constraints.

Suggested generic concept: **constraint**

Possible examples:

- amount limit;

- asset limitation;

- account limitation;

- transaction limitation;

- territorial limitation;

- purpose limitation;

- counterparty limitation;

- prior approval requirement;

- joint-action requirement;

- prohibition on self-contracting;

- prohibition or limitation of substitution;

- other national-law restrictions.

Where possible, constraints should use structured vocabulary rather than free text.

## 13. Relationship with the underlying authority

The model should distinguish between:

**A. The electronic PoA attestation**

and

**B. The underlying legal act the legal act that established the authorization**

The electronic attestation may represent or evidence the authorisation, but it does not necessarily constitute the underlying legal act itself.

Suggested relationship:

**PoAAttestation  
**→ represents / evidences**  
UnderlyingAuthorisation**

This distinction is important in legal systems where the authority originates in a legal document (paper or digital) such as:

- a notarial deed;

- a corporate decision;

- a court order;

- a Public Administration decisión;

- or another legally recognised act.

## 14. Issuer

Suggested concept: **issuer**

The actor issuing the electronic attestation representing the PoA.

The issuer should not automatically be equated with:

- the authoriser;

- the represented entity;

- the authentic source;

- or the competent authority.

These roles may coincide, but the model should allow them to remain separate.

## 15. Relying Party

Suggested concept: **relyingParty**

The relying party uses the PoA in order to determine whether the authorised person is entitled to perform a given action.

The relying party should be capable of interpreting:

- scope;

- constraints;

- authorisation rules;

- assignment rules;

- delegation rules;

- validity;

- revocation/status;

- and, where relevant, references to authentic sources or competent authorities.

The semantic model provides the information needed for this assessment.

The **legal effect of relying on the PoA remains governed by applicable law**.

## 16. Proposed minimum Common PoA dataset

For a first mapping exercise, the following could form the core dataset:

| **Element** | **Description** | **Requirement** |
|----|----|----|
| PoA identifier | Unique identifier of the PoA | Mandatory |
| representedEntity | Person/entity represented | Mandatory |
| authoriser | Person(s) granting the authorisation | Mandatory |
| authorisedPerson | Person/entity receiving authorisation | Mandatory |
| scope | Fully constrained authorisation | Mandatory |
| modeOfExercise | How the mandatee may exercise the authorisation (Alone, Jointly, AnyOfGroup, MinimumNumber, Unanimous) | Conditional |
| assignmentRule | Joint representation configuration | Conditional |
| delegationAllowed | Whether further delegation is possible | Recommended |
| delegationRule | Conditions for delegation | Conditional |
| legalBasis | Legal act/instrument establishing the voluntary authority | Mandatory |
| authenticSource | Source used to verify existence, content or status, where applicable | Mandatory |
| competentAuthority | Authority recognised under applicable national law in relation to the PoA | Mandatory |
| formalRequirement | Applicable form requirement | Conditional |
| validFrom | Start of validity | Recommended |
| validUntil | End of validity | Conditional |
| status | Current status | Mandatory |
| revocationSource | Source for revocation/status verification | Recommended |
| issuer | Issuer of the attestation | Mandatory |
| jurisdiction | Relevant legal jurisdiction | Recommended |
| underlyingAuthorityReference | Reference to underlying act/instrument | Recommended |

## 17. Conceptual structure

A simplified structure could therefore be: **Power of Attorney**

- → identifies **Represented Entity**

- → is granted by **Authoriser**

- → appoints **Authorised Person**

- → contains **Scope**

- → Scope contains **Constraints**

- → is governed by **Authorisation Rule**

- → may contain **Assignment Rule**

- → may contain **Delegation Rule**

- → derives from **Legal Basis**

- → must be supported by **Authentic Source**,

- → must involve **Competent Authority**

- → may be subject to **Formal Requirements**

- → has **Validity / Status**

- → may have **Revocation Information**

- → is represented electronically by **PoA Attestation**

- → issued by **Issuer**

- → interpreted/verified by **Relying Party**

## 18. Relationship with the GAM

For mapping purposes, the PoA should in principle be treated as a **specific form of authorisation with external representation effects**.

Possible high-level mapping:

| **Generic PoA**    | **GAM**                          |
|--------------------|----------------------------------|
| representedEntity  | representedEntity / subject      |
| authoriser         | authorizer                       |
| authorisedPerson   | authorizee                       |
| scope              | scope                            |
| constraints        | scope constraints                |
| modeOfExercise     | authorization rule               |
| assignmentRule     | assignment rule                  |
| delegationRule     | delegation / authorization chain |
| legalBasis         | legal basis                      |
| validity           | validity                         |
| issuer             | issuer                           |
| authenticSource    | source/reference                 |
| competentAuthority | authority/source role            |

The precise mapping should be validated together once the current GAM formalisation in RDF(S)/OWL + SHACL is available.

## 19. Legal neutrality principle

The common PoA model should follow the principle:

**Semantic interoperability should not require legal harmonisation.**

The model should therefore describe:

- who is authorised;

- to do what;

- on whose behalf;

- under which limits;

- under which rules;

- and on which legal/source basis;

without harmonising the substantive national rules that determine whether the PoA is legally valid or effective. The model nevertheless records the legal/source elements needed to distinguish a PoA from a generic internal or technical authorisation.

Validity and legal effects remain subject to:

- applicable EU law;

- applicable national law;

- the relevant legal instrument;

- competent authorities;

- and authentic sources where required.

## 20. Points to compare with the Nordic model

For the proposed comparison session, it may be useful to check whether the Nordic model already contains equivalents for:

1.  represented entity;

2.  authoriser;

3.  authorised person;

4.  fully constrained scope;

5.  authorisation rule;

6.  assignment/joint representation rule;

7.  delegation/substitution;

8.  authorization chain;

9.  legal basis;

10. authentic source;

11. competent authority;

12. formal requirements;

13. validity;

14. revocation/status;

15. underlying authority reference;

16. issuer;

17. relying-party verification requirements.

The comparison could then classify each element as:

- **already common**;

- **same concept, different terminology**;

- **present only in one model**;

- **requires clarification**;

- **potential GAM gap**.

## 21. ProvenanceProof, competent authority and legally effective evidence of a PoA

Following further clarification on the EBWV model, the \`provenanceProof\` mechanism can be used to technically link the evidence from which a person's authority derives.

However, in the case of a Power of Attorney, the model must preserve two separate requirements:

1\. the **legal creation of the PoA**, including the intervention of a notary or other competent authority whenever required by the applicable national law; and

2\. the **authoritative evidence of the existence**, content, scope, validity and status of the PoA, which must derive from the relevant authentic source recognised under the applicable law.

“provenanceProof” should therefore be understood as a mechanism for carrying and linking evidence of authorisation. It does not replace either the legal act by which the PoA is granted or the intervention of the competent authority required by national law.

### 21.1 Legal creation of the PoA

A PoA must be created in accordance with the requirements of the applicable national law.

Where such law requires:

- notarial intervention;

- intervention by another competent authority;

- a specific form;

- verification of identity, capacity or authority;

- registration;

- or any other substantive or procedural requirement,

- those requirements must continue to apply.

The use of an EBWV, an EAA or a “provenanceProof” chain must not enable the creation of a legally effective PoA without compliance with those national-law requirements.

Accordingly:

**The existence of a technically valid provenance chain does not replace the intervention of the notary or other competent authority required for the granting of the PoA under applicable national law.**

### 21.2 Evidence of the existence and legal status of the PoA

Once the PoA has been validly created, evidence of its existence and legal status must derive from the relevant authentic source or competent authority recognised under the applicable law.

That authoritative evidence should support, where relevant:

- the existence of the PoA;

- the identity of the represented person or entity;

- the identity of the attorney;

- the scope of the powers;

- any limitations or conditions;

- delegation or substitution rights;

- validity;

- amendments;

- revocation;

- suspension;

- expiry;

- and any other legally relevant status information.

A PoA attestation stored in or presented through a wallet may carry this information, but the wallet itself is not the authoritative source of that legal information.

The legal evidentiary value must derive from the authentic source or competent authority from which the information originates.

### 21.3 Function of “provenanceProof”

“provenanceProof” may be used to demonstrate the origin of the authority of the person granting or exercising a subsequent power.

For example, it may contain:

- evidence of a PoR;

- an existing PoA;

- several EAAs jointly evidencing the relevant authority;

- or another legally recognised credential.

However, where an existing PoA is used as “provenanceProof”, the PoA credential should be understood as carrying evidence derived from the relevant authentic source.

The relying party should therefore be able to verify, directly or through an appropriate trust mechanism, that the PoA reflected in the credential corresponds to the information maintained by the competent authority or authentic source.

### 21.4 Derived PoA and subsequent delegation

Where Attorney A holds a valid PoA and wishes to grant or subdelegate further powers to Attorney B, two different questions must be answered:

**First**: does Attorney A have sufficient authority to grant or subdelegate those powers?

This may be evidenced through “provenanceProof”.

**Second:** has the new PoA been legally created in accordance with the applicable national law?

This requires compliance with the legal requirements applicable to the new PoA, including intervention by a notary or other competent authority where required.

Therefore, the technical relationship:

**PoA2 Attestation**

“provenanceProof = PoA1 Attestation”

does not mean that PoA2 is created automatically from PoA1.

Rather, it means that PoA1 is part of the evidence demonstrating that Attorney A had authorisation to grant PoA2.

The creation of PoA2 remains a separate legal act.

### 21.5 Legally accurate scenario within the EWB/EBWV framework

Within the European Business Wallet (EWB/EBWV) framework, a PoA chain should be understood as a chain of authority in which each subsequent power is legally based on, and remains within, the authority validly established at the previous level.

The EWB/EBWV may technically carry, present and verify that chain through the “provenanceProof” mechanism. However, the technical credential chain does not replace the legal requirements applicable to the creation of each PoA.

The scenario should therefore be understood as follows:

**Represented entity / person**

→ person acting on its behalf proves sufficient authorisation

→ the competent authority recognised under the applicable national law intervenes where required

→ PoA1 is legally granted

→ the existence and legal content of PoA1 are recorded or supported by the relevant authentic source recognised under the applicable national law

→ a PoA1 Attestation may be issued and made available through the EWB

**Attorney A wishes to delegate or grant further powers:**

→ Attorney A presents PoA1 through the EWB as evidence of authorisation

→ PoA1 forms part of the provenance chain demonstrating the origin of Attorney A's authorisation

→ the EWB/EBWV enables the technical presentation and verification of that provenance information

→ PoA1 is verified against the relevant authentic source / competent authority

→ the competent authority verifies, where required under applicable national law, that Attorney A has sufficient authority to grant the subsequent PoA

→ the competent authority recognised under the applicable national law intervenes again, where required

→ PoA2 is legally granted

→ the existence and legal content of PoA2 are recorded or supported by the relevant authentic source recognised under the applicable national law

→ a PoA2 Attestation may be issued and made available through the EWB to Attorney B.

**The resulting EWB technical credential chain may therefore be:**

PoA2 Attestation

“provenanceProof = PoA1 Attestation”

and, where relevant:

PoA1 Attestation

“provenanceProof = evidence of the authorisation of the person who granted PoA1”

This creates a verifiable chain of provenance and authorisation within the EWB/EBWV ecosystem.

However, the EWB does not create the underlying legal authority. Its role is to carry, present and technically verify the relevant evidence and provenance chain.

The legal validity of each link in the chain depends on:

- the applicable national law;

- the intervention of the competent authority where required;

- and the authoritative evidence provided by the relevant authentic source.

Accordingly, the \`provenanceProof\` mechanism supports technical verification of the chain of trust within the EWB, while the legal effects of the PoA remain grounded in the applicable national law and in the legally recognised competent authority and authentic source.

Both PoA attestations must ultimately be supported by authoritative evidence originating from the competent authority or authentic source recognised under the applicable national law.

### 21.6 PoR, authorisation and PoA

The same EBWV technical mechanism may also be used for other forms of authority, but their legal nature must remain distinct.

For example:

Business Register → EUCC → CEO

may evidence the CEO's PoR.

The CEO may subsequently issue an authorisation to another person.

That authorisation is not automatically a PoA.

Only where the underlying legal act satisfies the requirements applicable to a Power of Attorney should the resulting relationship be treated as a PoA.

Therefore, the model must not infer the legal category of the authority merely from the presence of a credential or “provenanceProof”.

### 21.7 Authentic source and legally effective evidence

For PoA purposes, the model should preserve the following principle:

The evidence having legal effects regarding the existence, content and status of a PoA must originate from, or be verifiable against, the competent authority or authentic source recognised under the applicable national law.

This means that credential chaining cannot transform:

- the wallet;

- the holder;

- the issuer of a technically valid credential;

- or a previous credential

- into the authoritative legal source of the PoA unless the applicable legal framework recognises that actor as such.

The roles of:

- competentAuthority;

- authenticSource;

- issuer;

- legalBasis;

- and credential holder

must therefore remain conceptually separate.

### 21.8 Verification by the relying party

A relying party should be able to verify:

- the technical integrity of the credential chain;

- the authorisation of the person granting or exercising the power;

- the scope and limitations of each relevant authority;

- whether delegation or subdelegation is permitted;

- and the current legal status of the PoA against the relevant authentic source or competent authority.

Technical verification alone should not be sufficient where the applicable law requires authoritative verification of the legal status of the PoA.

Accordingly:

**Cryptographic verification proves integrity and provenance; authoritative verification against the competent authority or authentic source proves the legally relevant existence and status of the PoA.**

### 21.9 Technology-neutral model

The Common Generic PoA Model should remain technology-neutral.

Technical mechanisms such as:

- DIDs;

- assertion methods;

- authentication proofs;

- challenges;

- credential chaining;

- or “provenanceProof”

may support implementation, but they must not replace the legal concepts or safeguards applicable to Powers of Attorney.

The model should therefore remain focused on:

- legal origin of the authority;

- represented person or entity;

- grantor;

- attorney;

- scope;

- limitations;

- delegation rights;

- competent authority;

- authentic source;

- validity;

- revocation;

- and other applicable legal requirements.

“provenanceProof” carries evidence of the origin of authorisation; it does not create a Power of Attorney.

Where national law requires notarial or other competent-authority intervention, that intervention must remain necessary for the creation of each PoA.

The legally effective evidence of the existence, content and status of a PoA must originate from, or be verifiable against, the competent authority or authentic source recognised under applicable national law.

The wallet may store and present a PoA credential, but it does not become the authoritative source of the Power of Attorney.

## Working principle

The aim of this proposal is not to create another parallel PoA model.

It is intended as a **common PoA reference profile within the GAM**, using the GAM as the general semantic framework and identifying those elements that are genuinely specific to a Power of Attorney. In particular, the PoA profile requires a legally recognised basis and identification of the competent authority, thereby preserving the distinction between PoA and generic authorisations.

This should make it possible to compare the Nordic model.
