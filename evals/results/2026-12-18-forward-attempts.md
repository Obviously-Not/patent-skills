# Independent forward task attempts: remaining 19 skills

**Retracted on 2026-12-18 and superseded by [the rerun](2026-12-18-rerun.md).** These attempts were run on fixtures that stated several of the expected answers, since removed, and on skill text that has since changed. Line locators below refer to the fixtures as they stood at commit 0e385aa, not to the current files. Fixture line counts at 0e385aa: I=15, R=14, P=18, G=18, C=18, F=42, D=3, J=7. Do not cite these results as evidence of skill quality.

These are completed synthetic work-product attempts, not validated real-world legal results. Only raw fixtures and skill packages were read. Source IDs: I=invention-notes.md, R=research-record.md, P=practice-record.md, G=governance-record.md, C=cache.py, F=figures.json, D=data.csv, J=draft.json. Line locators refer to the raw files in evals/fixtures; their identities were recorded during the run. Full supplied source lines were checked by each skill's quotation helper. Matching source text does not validate its substance. All unresolved reviewer decisions below remain open.

## 1. patent-scanner : concept analysis

**PS1 supported candidate:** content-bound approval with execution-time recheck, I:3-5. Representative implementation: the server records a digest of payee, amount, and currency on approval; at execution it recomputes the digest and rejects a changed transaction. Technical mechanism: compare execution content against content recorded at an earlier approval event. Invariant insight: authorization is tied to approved transaction content rather than a free-standing permission. Product objective inferred: prevent execution of transactions changed after approval.

Remembered, unsearched techniques: transaction signing, content-bound authorization, and time-of-check/time-of-use checks. The sequence and same-content relationship are documented; no difference from those known techniques is established yet. Retain PS1 as a precise investigation target, not a novelty finding. Set aside “smart” as a functional label and “40 percent faster” as an unsupported sales assertion (I:7-8). The one-use marker is mentioned but concurrency semantics are unknown (I:5-6). Serialization, algorithm, expiry, baseline, and product demand are unknown. Ask what was tried before, why it failed, and whether the actual recheck occurs at the final execution boundary. No scores or filing verdict.

## 2. code-patent-validator : code search preparation

**CV1:** C:5-18 implements an OrderedDict LRU cache. Reads and writes move the key to the newest end; writes exceeding capacity pop the oldest item. No supported special difference exists. Research target is confirming/documenting the ordinary mechanism, not validating uniqueness. Fixture source identity was recorded during the run; History not read.

| Service | Exact proposed query | Purpose | Status |
|---|---|---|---|
| Google Patents | least recently used cache ordered dictionary | Broad mechanism | not_run; plain text, service syntax unverified |
| Google Scholar | LRU cache access recency replacement | Earlier algorithm descriptions | not_run; plain text, syntax unverified |
| General web search / Python documentation | OrderedDict move_to_end popitem last False LRU | Public implementation/manual seeds | not_run; plain text, syntax unverified |

Useful reference fields: key lookup, recency refresh on read/write, capacity condition, oldest-item eviction, update semantics, source version/date, and public-access evidence. Next inspect original manuals/public implementations, then relevant patent seeds and their backward/forward citations/classifications. No CPC code guessed. Relevant comparison/filing dates unknown. Keep any single-reference explanation separate from a multi-reference theory; technical resemblance is not a legal conclusion.

## 3. patent-validator : concept search preparation

**PV1=PS1:** approval-time digest of payee/amount/currency, followed by execution-time recomputation and changed-content rejection (I:3-5). The recheck relationship, rather than the label “smart approval,” is the search target.

| Service | Exact proposed query | Purpose | Status |
|---|---|---|---|
| Google Patents | transaction approval content digest | Broad vocabulary | not_run; plain text, syntax unverified |
| Google Patents | payment authorization digest execution comparison payee amount currency | Linked sequence | not_run; plain text, syntax unverified |
| Google Scholar | transaction signing time of check time of use authorization | Earlier terminology/NPL | not_run; plain text, syntax unverified |
| Google Patents | single use authorization concurrent execution transaction digest | One-use/concurrency gap | not_run; plain text, syntax unverified |

Register to populate: identity, original passage/locator, each operation and its order, stored-state binding, differences, actual filing/publication dates, accessibility, and earlier-document support. Disconfirmation question: does one source already disclose recording the approved content and comparing the same transaction again at execution? Combination question: which sources supply each step, why join them in this arrangement, with what expected success and contrary evidence? Obtain dated designs, prototypes, public-disclosure events, measurements and application records separately. No actual search performed and no generated references.

## 4. invention-interview : brief and focused questions

Brief: a server records a transaction-content digest when approval occurs and rechecks content at execution, rejecting changes (I:3-5). Illustration, not a recorded experiment: if an approved payee or amount changes, the described mechanism is intended to reject that changed transaction; exact encoding and comparison implementation remain unknown. The notes do not establish what happens after an unchanged comparison or how one-use state is consumed. No alternatives are inventor-confirmed. A proposed alternative for discussion is directly comparing stored approved fields; ask whether it preserves the intended behavior and security assumptions. Sales' speed claim is unmeasured. Ada recalls suggesting content-bound approval; Ben implemented code; neither fact settles claimed contributions (I:10-12).

Focused questions: (1) What bytes form the digest, and how are absent values, currency and equivalent encodings handled? (2) At what execution boundary is the comparison made, and can content change afterward? (3) What state ensures one use when two requests overlap, and what happens on retry/failure? (4) What expiry, earlier approach, test workload, and dated contribution records actually exist? Next step: confirm these answers and revise the mechanism brief without silently adding defaults.

## 5. technical-disclosure : partial draft for review

**Technical problem and mechanism.** A transaction can change between approval and execution. The supplied notes describe binding approval to payee, amount and currency by recording their digest and checking the transaction again at execution (I:3-5). Prevention of changed-content execution is the supported technical purpose; increased throughput is not established.

**Representative implementation.** On approval, a server records a digest representing the payee, amount and currency. At execution, it computes the digest again and rejects a changed transaction. The exact digest function, serialization, record association, equality comparison, approval source and unchanged-content execution path are not documented. The design mentions a one-use marker, without explaining marker creation, consumption, retry or simultaneous executions. Expiration behavior is unknown (I:5-8,14-15).

**Three levels.** The concrete implementation uses server-stored transaction digests. Its mechanism connects an earlier approval record to a later execution-content check. Its invariant is preserving the relationship between the approved transaction content and content permitted to execute. Variations may be explored only if that relationship remains; no substitution is established by the notes.

**Illustration and evidence.** As an illustrative walkthrough, changing the approved amount before execution is intended to trigger changed-transaction rejection. This is not a measured test or a complete implementation. No working values or supported ranges are supplied. The “40 percent faster” statement lacks baseline, workload and measurements. Define approval digest as the recorded content representation and execution digest as the recomputed representation; this terminology is editorial, not supplied design detail.

**Proposed figure:** a sequence diagram of approval → stored digest → execution recomputation → mismatch/rejection, with unknown marker and success paths visibly marked. No figure supplied. Potential direct-field comparison is an agent-proposed alternative requiring confirmation, not an earlier disclosed embodiment. Source map: sequence I:3-5; gaps I:5-8,14-15; contributors I:10-12.

Twenty-property review: 1 mechanism supplied; 2 changed-content problem inferred with recheck relationship; 3 prior approach/tradeoffs missing; 4 server/digest roles partial; 5 ordering supplied but internal operations missing; 6 comparison implied, calculation unspecified; 7 changed-content rejection supplied, success/retries missing; 8 fields supplied, encoding/storage missing; 9 server supplied, hardware/location unknown; 10 approval event supplied, UI not applicable absent further facts; 11 rejection supplied, race safeguards missing; 12 complete implementation missing; 13 illustration only, measurements missing; 14 preferred implementation/reason missing; 15 no confirmed substitutions; 16 ranges/defaults missing; 17 terms provisionally defined; 18 figure proposed only; 19 narrative present but incomplete; 20 build-blocking questions are serialization, association, execution boundary, concurrency, retry and expiry. No completeness score.

## 6. prior-art-research : imported-reference comparison

Scope: imported synthetic descriptions, R:3-14 and I:3-8. No external patent/NPL database queries; no fictional title was searched. Comparison date is supplied as 2024-08-01, not established as an actual claim effective filing date.

| Feature | Imported A, R:3-5 | Imported B, R:7-10 |
|---|---|---|
| Approval-time content digest | Stated | Initial approval not described |
| Execution-time digest comparison | Not described | Stated |
| Whole linked approval/recheck sequence | Not expressly stated | Not expressly stated |
| One-use concurrency mechanism | Not supplied | Not supplied |

A is a fictional paper asserted published 2025-03-01, later than the comparison date, without archive evidence. B is a fictional application asserted filed 2023-04-01 and published 2025-05-01; its asserted 2022-04-01 provisional is missing. Keep all dates separate; do not assign B's provisional date to the teaching. No original references were inspected, so these are comparisons of imported accounts, not verified original teachings.

Separate combination theory: join A's recorded approved digest to B's execution comparison. A possible reason, labeled hypothesis, is detecting changes after approval. Required evidence: contemporaneous reason, compatible transaction association/encoding, expected success, applicable date route, and any contrary teaching. Neither summary expressly provides the complete sequence, but that alone does not defeat a combination theory. Next obtain full references and earlier supporting documents, then investigate original availability. No anticipation, novelty, or FTO conclusion.

## 7. software-eligibility-review : factual worksheet

Jurisdiction, forum and relevant claim effective date are unknown. Question for the requesting practitioner: which jurisdiction and examination/litigation setting should govern the next stage? No jurisdiction-specific test applied here.

| Source/limitation | Operation | Improvement/evidence | Opposing account/gap |
|---|---|---|---|
| I:3-5 engineering concept | Store approved digest; recompute at execution; reject changes | Causal account: later content is checked against approved content | Could be characterized as enforcing transaction permission through generic comparison; actual claims absent |
| J:5 claim 1 | Assign a credential to a frequency bucket | No causal technical improvement described in J:6 | Classification result named without frequency rule or credential definition |
| J:5 claim 2 | Method of claim 9; entries evicted | Dependency cannot resolve; no eviction mechanism | Missing parent claim and functional result |

The cache draft and approval notes describe different mechanisms. Do not import I's digest/recheck features into J's claims or treat them as supporting disclosure. Strongest positive account concerns the approval notes' specific content-and-timing relationship, which the actual cache claims do not recite. No benchmark supports speed. Authority/proposition cells remain unverified pending jurisdiction. Next obtain the intended claim set and resolve whether these documents belong to the same invention.

## 8. inventorship-record : contribution matrix

| Subject matter | Person | Asserted contribution/source | Date/type | Follow-up |
|---|---|---|---|---|
| Content-bound approval | Ada | Recalls suggesting it, I:10 | Unknown; later recollection | What exact operations did she conceive? Locate dated artifacts. |
| Implemented code | Ben | Implemented code, I:10 | Unknown; narrative assertion | Which technical choices or combinations did he originate, beyond implementing instructions? |
| Execution-time recheck | Unknown | Mechanism I:3-5; no attribution | Unknown | Who proposed timing and binding, and with whom? |
| One-use marker/concurrency | Unknown | Mention I:5-6 | Unknown; operation incomplete | Who conceived marker behavior and concurrent handling, if anyone? |

No complete proposed claims or dated chronology supplied. Conception dates, reduction to practice, code authorship, assignment and filing remain separate unknown fields. AI role, other collaborators and disputed accounts are unknown. No legal framework applied and no inventor selection made. Request independent accounts and contemporaneous notes before reconciling contributions.

## 9. disclosure-priority-timeline : factual chronology

| Asserted date | Event/source | Subject matter/access/family limits |
|---|---|---|
| 2022-04-01 | B provisional claim, R:9-10 | Document and supporting teaching unavailable |
| 2023-04-01 | B application filing, R:7-9 | Execution comparison described in summary; filing is not publication |
| 2023-06-01 | Purported parent filing, P:15-18 | No parent document, continuity or inventor record |
| 2024-08-01 | Comparison date, R:12 | User-supplied benchmark only |
| 2025-03-01 | A publication, R:3-5 | Approval digest; public date asserted, no archive capture |
| 2025-05-01 | B publication, R:7 | Original record not supplied |
| 2026-11-01 | Purported parent issue, P:15-16 | Issue assertion, not verified status |
| 2026-12-01 | Illustrative action, P:3-8 | Mailing/docket unavailable |

Do not infer B and the purported parent belong to one family. No inventor disclosure/sale/use events or confidentiality terms are supplied. Map earlier support separately: A approval only; B recheck only; B provisional unknown; parent all limitations unknown. No deadline or effective-priority calculation requested/performed. Jurisdiction and actual event evidence remain necessary for timing analysis; no one-year countdown inferred.

## 10. patent-figure-audit : supplied inventory only

Executed reconcile_figures.py against F. Counts: drawing figures {2A}=1; text figures {2A,3}=2; drawing characters {102,102a}=2; text characters {102}=1. Each supplied value occurs once in its inventory. FIG. 3 at paragraph 5 is unmatched by drawing inventory; character 102a (index), sheet 1, is unmatched by text inventory. No unmatched drawing figure or text character. Figure 2A matches; suffix preserved. Character 102 has names cache/caches: likely singular/plural, requiring human context rather than automatic error. Sheet 2 bottom-right remains unreadable; no label guessed. Original/replacement status and extraction method unknown. No images, margins, scale, line quality or depicted-component consistency checked. Proposed actions: inspect actual FIG. 3 context, supply/confirm 102a terminology, and reread unreadable region. Helper exit 1 signals review findings, not a runtime failure; needs_review=true.

## 11. office-action-review : arguments-only preparation

Record: P:3-8 is an illustrative summary, not the full action. Ground OA1: section 103, claims 1-2, fictional A+B. Item OA2: FIG. 3 brief-description objection. Prior-action changes unknown. Printed three-month period is recorded, not converted into a verified docket deadline. Claims from P:10-12 are summaries, not J's unrelated cache claims. Approach: arguments for OA1; explain missing record and defer a separate drawing correction for OA2. No claim amendments, signatures or filing.

Candidate outline: “Claim 1 requires content-bound approval followed by execution-time recheck. The response should identify where the cited teachings establish that relationship and address the action's stated reason for combining them. The supplied action summary does not reproduce the passages or rationale, so no omission by the examiner is asserted here. Claim 2 additionally requires a one-use marker; the response should separately address the cited support and the rationale for adding that feature.”

Do not argue solely that neither reference alone contains the combination; section 103 allows a combination inquiry (checked sources in task 19). Strongest opposing theory is predictable use of execution comparison with recorded approval content. No evidence establishes unpredictability or teaching away. Concurrent-execution prevention is not supplied and must not be imported into claim 2. For OA2, obtain sheets and exact description before proposing text. Required: full action/current claims, cited passages, references, prosecution history, mailing record and actual docket. No 103 merits conclusion from summaries.

## 12. continuation-review : candidate direction comparison

Family: P:15-18 asserts parent filing/issue dates but no complete parent, claim history, benefit references or pending child. Commercial target unspecified. No assertion that a continuation route is presently available; verify actual chain/status and current procedural requirements before selecting a filing route.

| Direction | Relative to summarized P claims | Candidate support and limits |
|---|---|---|
| CR1: server arrangement focused on stored approval content and execution comparator | Reframes claim 1's method into cooperating server functions; not automatically broader | I:3-5 gives sequence, not confirmed parent disclosure or apparatus structure |
| CR2: representation/normalization behavior | Would add how equivalent content is encoded/compared | I:6-7 explicitly leaves serialization unknown; engineering discussion only, no parent support established |
| CR3: concurrent one-use enforcement | Would add simultaneous-request handling beyond marker mention in claim 2 | I:5-6 and P:11-12 leave behavior unknown; do not insert an atomic operation |

No requested candidate claims drafted. Next compare CR1 against actual parent text and claims before drafting; retain CR2/CR3 as unsupported questions. Hypothetical observability: changed-content rejection might be tested through authorized product interfaces, while internal digest state may remain hidden. Alternative architectures and actual commercial relevance unknown. No reasons for allowance, broader scope, priority or legal new-matter classification invented.

## 13. ownership-license-record : evidence register

| Proposed link/permission | Supplied evidence | Missing determination inputs |
|---|---|---|
| Contractor → intended assignee | G:10-11 reports future assignment language | Full signed agreement, parties, dates, subject matter, conditions, separate transfer instrument and recordation |
| Founder/prior employer | G:12-13 says agreement absent | Employment jurisdiction, excluded inventions, resources/time, actual instruments and contribution dates |
| Repository license | G:11-12 describes Apache-2.0 | Exact license/version file, contributors, origin of incorporated code, patent-grant scope/termination language |

The narrative is not a verified complete instrument. Do not convert a reported promise into a completed transfer or infer all patent permissions from an Apache label. Contribution versus title: Ada/Ben records were not supplied to this scoped task; G identifies no invention-specific contributor chain. Next collect instruments and trace actual executed transfers and grants. No clause enforceability, patent title or FTO opinion; no contact or recording performed.

## 14. ai-data-flow-review : requirement matrix

Documented narrative flow (G:3-8): engineers' client → localhost proxy → external inference endpoint https://model.example.test. This reports configuration, not observed traffic; model/host/version, payload boundaries and actual region unknown. Localhost does not establish local inference. Extraction, embeddings, storage, logs, telemetry, crash reports, backups, training use, subprocessors and retention are unobserved.

| Requirement | Available evidence | Finding/action |
|---|---|---|
| Processing in United States | No region setting/terms; physical location unknown | Unverified; obtain processor-region evidence and terms |
| Prior approval of tools | Approval unknown | Unverified; obtain approval record before using protected material |
| Approved-software list | Draft protective-order reference; list missing | Obtain actual applicable order/list; do not infer approval |
| No confidential production uploads | G:18 | Review synthetic/redacted inputs only; no production upload performed |

Options for client review: document an approved configuration with region/retention controls, or evaluate approved on-device processing. Neither is implemented or certified compliant. No traffic test or routing/security change performed.

## 15. patent-investment-brief : decision preparation

Objective: possible licensing benefit (G:16-18), not established demand. Mechanism: approved transaction content is checked again at execution (I:3-5). Possible copier benefit is changed-content rejection; speed benefit is unsupported. External mismatch rejection may be observable, but server digests, actual use, markets, customers and infringement evidence are unknown. Candidate design-around hypothesis: retain and directly compare approved fields or restructure authorization/execution; engineering and claim review needed.

Alternatives to evaluate: controlled secrecy (controls unknown), controlled publication (timing consequences need review), and execution advantage. No protection path chosen. Product life, jurisdictions, budget ceiling and disclosure events are unknown.

Staged budget worksheet: investigation/disclosure; optional provisional versus direct filing; prosecution; issue; maintenance; optional international work. Every amount is TBD; no fee lookup or practitioner quotation performed, so no current cost estimates asserted. Separate public fees from practitioner/service charges when populated. Next-spend gate: technical gaps resolved, actual market/licensing objective identified, and scoped quotes available. Pause trigger: no commercial anchor or no evidence of useful differentiation after research. No revenue forecast, patent valuation, numerical score, or filing recommendation.

## 16. inclusive-invention-intake : four-engineer pilot

Proposed four-week pilot, one reviewer, respecting G:15-18. Accept a short approved-channel conversation, sketch or notes; provide async text and accessible alternatives according to voluntary needs. No production uploads and no demographic inference.

Five questions: What problem occurred? What technical operation changed? Walk through one example and failure. What evidence exists? Who proposed which technical feature? Require only topic/contact, mechanism sketch and confidentiality restrictions to route intake; defer long forms.

Proposed workflow: reviewer acknowledges within two working days and sends substantive feedback within five; team confirms capacity before adopting these targets. Reserve two 15-minute interviews weekly. Track open questions; schedule one follow-up and permit resubmission. Include contractors/earlier collaborators voluntarily; participation is not inventorship or ownership. Feedback example: “The approval/recheck sequence is clear; please explain overlapping requests and supply the comparison workload.”

Baseline is unknown, so record current intake/feedback performance first. Aggregate metrics: participating engineers / 4 invited; interviews completed / accepted intakes; feedback delivered / completed interviews; time to feedback; resolved questions / questions raised; repeat participants / prior participants. Count ideas separately from people, document stage eligibility and incomplete records, and avoid demographic rankings or causal claims from this pilot.

## 17. patent-data-audit : recomputed cohort audit

D:1-3 supplies application-level aggregate counts; source query, snapshot date, cohort definition and selection rules unknown. Recomputed totals and rates:

| Cohort | Applications | Granted | Ended | Pending | Granted/all | Granted/resolved | Pending/all |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2020 | 100 | 90 | 10 | 0 | 90% | 90% (90/100) | 0% |
| 2025 | 100 | 70 | 0 | 30 | 70% | 100% (70/70) | 30% |

Partitions sum to 100 in both rows, assuming mutually exclusive categories. The all-filed grant share differs by 20 percentage points, but cohort maturity differs. Dropping pending changes the denominator and makes the newer resolved-only rate 100%; that is not its eventual grant rate. Corrected wording: “At the unspecified snapshot, 90 of 100 applications in the 2020 cohort and 70 of 100 in the 2025 cohort had been granted; 30 newer applications remained pending.” No published claim was supplied, so this is a proposed descriptive statement. Cannot infer declining examination success, causation, or a person's odds. No raw-record duplication, family linkage, technology mix, uncertainty interval or causal adjustment can be checked from two aggregate rows. Accessible table supplied; no chart requested.

## 18. family-term-review : sourced chronology, no expiry verdict

P:15-18: one purported parent; actual filing asserted 2023-06-01, issue asserted 2026-11-01, PTA asserted 150 days from unsupported spreadsheet. Earliest benefit chain, jurisdiction, claim sets, official PTA calculation, PTE, disclaimers, ownership, maintenance and status observation are unknown/not supplied. No pending child is supplied; that is not proof none exists. No other family member established. R's fictional B is not imported as a related member.

No expiration calculation requested or performed. Do not calculate from issue date, attach the unsupported 150 days as verified adjustment, or infer current enforceability. Next obtain official filing/continuity/issue records, PTA/PTE notices, disclaimer instruments, fee/status records and related claim sets. Then evaluate actual chronology and claim relationships. Cellect/Allergan/Baurin are relevant authority leads, but their primary texts/subsequent status were not checked in this task and no configuration-specific ODP proposition applied. No blanket disclaimer or remedy recommendation.

## 19. patent-authority-research : checked versus unverified memo

Question: prepare arguments for a synthetic US utility section 103 rejection of claims 1-2 over A+B, without amendments (P:3-12). Working forum assumption: USPTO examination; full action, current claims, prior-art originals and effective dates remain missing. Research checked in this session dated 2026-12-18; this is a bounded source check, not comprehensive citator research.

**Direct answer:** focus on the claimed relationship, the actual asserted combination rationale and evidence for the dependent feature. The absence of a single reference with the whole sequence is insufficient by itself for a section 103 response. The checked statute addresses the claimed invention as a whole against prior art before its effective filing date. [USPTO statutory text, section 103](https://www.uspto.gov/web/offices/pac/mpep/mpep-9015-appx-l.html).

**Checked source ledger:**

- 35 USC 103, reproduced in official USPTO Appendix L, heading and paragraph at web lines 671-676: whole-invention obviousness and relevant timing; statute, distinct from agency guidance. Also read section 102(a), (b), (d), web lines 622-642, to identify publication versus earlier-filed-document routes and earlier-subject-matter support questions. Application of those routes/exceptions is unresolved because actual documents, inventors, dates and entitlement evidence are absent. House Code URLs failed; this is the official USPTO reproduction, not a successful House Code check. [Official statutory appendix](https://www.uspto.gov/web/offices/pac/mpep/mpep-9015-appx-l.html).
- KSR International Co. v. Teleflex Inc., 550 US 398, 417-422 (2007), No. 04-1350, April 30, 2007: Supreme Court opinion, Federal Circuit judgment reversed/remanded. Read actual opinion text (not just syllabus), especially 418-419. It requires reasoned combination analysis while rejecting a rigid demand for precise express teachings. Independent known components do not alone establish the claimed combination; common sense and ordinary creativity remain available. This supports asking for an articulated rationale, not insisting that a reference expressly commands the combination. [Bound US Reports opinion, Library of Congress](https://tile.loc.gov/storage-services/service/ll/usrep/usrep550/usrep550398/usrep550398.pdf).
- MPEP 2143, revision R-01.2024 as displayed: agency examination guidance; read introductory paragraphs and rationale A findings. It calls for explained factual findings linking a proposed combination to the conclusion; it is not court precedent. [USPTO MPEP 2143](https://www.uspto.gov/web/offices/pac/mpep/s2143.html).
- Ball Aerosol & Specialty Container, Inc. v. Limited Brands, Inc., 555 F3d 984 (Fed. Cir. 2009), appeal 2008-1333, decided February 9, 2009: original court opinion read, including slip pp. 13-15. Explicit analysis is distinct from an express motivation statement within the prior-art documents. This limits an argument demanding literal combination instructions. Disposition includes reversal of the nonobviousness ruling for claims 1 and 5; this was district-court appellate review, not this examination record. Subsequent treatment not comprehensively checked. [Federal Circuit original opinion](https://www.cafc.uscourts.gov/opinions-orders/08-1333.pdf).
- Medivis, Inc. v. Novarad Corp., appeal 2024-1794, March 3, 2026: original opinion expressly labeled nonprecedential; IPR appeal. Read slip pp. 6-9: rejects overly rigid motivation analysis on its medical-imaging facts. Illustrates the opposing account; does not establish a rule deciding transaction approval claims. It affirms in part, reverses the no-motivation finding, and remands; subsequent rehearing/mandate history unverified. [Federal Circuit opinion](https://www.cafc.uscourts.gov/opinions-orders/24-1794.OPINION.3-3-2026_2655310.pdf).

**Application:** P supplies only a summary of the rejection, so no finding is made that the examiner actually omitted a rationale. Ask how approval-record content is associated with the execution check, what each cited passage teaches, why the skilled person would connect them, and how claim 2's one-use marker is addressed. Strongest opposing account is a predictable integration of related transaction-integrity operations. No evidence currently supports teaching away, unexpected results, or a 40-percent measured improvement. Do not add race-prevention limitations absent from the claim/disclosure record.

**Remaining source needs:** full Office Action/claims/references; direct Graham opinion for factual framework if used in final remarks; original In re Kahn if citing it directly rather than KSR's discussion; current examination guidance on relevant dates/earlier support; 37 CFR 1.111 and any drawing-response provisions if drafting procedural relief. No deadline/fee calculation or procedure recommendation made. A limited subsequent-authority web search located a later Netlist lead; its primary opinion/status was not opened, so no Netlist holding is adopted. No assertion that the authorities are free of negative treatment. Supreme Court original-host URL was inaccessible; LOC bound report supplied the actual KSR text. Candidate response in task 11 is factual and conditional, not signed legal remarks.

## Execution record and concrete workflow problems

Read all 19 SKILL.md files and report templates. Confirmed all 19 evidence guides byte-identical to the already read common guide. Read technical-disclosure's twenty-property checklist, patent-validator's search-method resource index, and patent-authority-research's resource index. No audit, implementation plan, tests, cases.json or criteria read.

Actually executed each of 19 bundled evidence.py helpers as `python3 <skill>/scripts/evidence.py verify <temp>/ledger.json`: all exited 0; each returned 120 matched, 0 not_found, 0 not_checked. This verifies the preserved full-line source passages, not the interpretations in this report. The same 120 source-line quotations were checked through each package; this is repeated helper execution, not 2,280 distinct semantic checks.

Actually executed `python3 patent-skills/patent-figure-audit/scripts/reconcile_figures.py patent-skills/evals/fixtures/figures.json`: exit 1 with needs_review=true, with the inventory findings listed in task 10. Exit 1 was meaningful review status, not missing runtime/resources.

Recomputed CSV partitions and three rates per cohort using supplied integer counts; the recomputed outputs are shown in task 17. No search planner query was executed. Imported-reference mode used for synthetic A/B. Only legal-authority primary sources and limited subsequent-authority searches used external tools; synthetic confidential production content not uploaded.

No missing bundled files or broken local helpers encountered. Material workflow friction/limits: (1) legal primary-host links sometimes inaccessible; fallback official sources and unchecked gaps needed explicit recording; (2) skill templates require substantial human/agent interpretation, and line verification supplies no semantic validation; (3) unsupported imported dates and incomplete parent/action records block real-world conclusions but do not prevent useful factual work; (4) actual drawings unavailable, so inventory audit cannot confirm image content; (5) proposed legal calculations and current fee budgets were left uncomputed rather than invented. No repository writes, commits, configuration changes, filing, contacts or subagents.
