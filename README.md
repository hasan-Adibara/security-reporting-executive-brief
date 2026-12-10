# Security reporting: the report is a decision instrument, not a record

A client CFO once asked me, ten minutes into a debrief, which page she was supposed to sign. That question taught me more about reporting than any style manual. The report is the only artifact most stakeholders will ever see of an engagement, and it is where technical excellence either becomes remediation or becomes shelf-ware. After twelve years and hundreds of reports -- including operator engagements where findings went to regulators -- my position is simple: a finding that is not acted on was not reported well, whatever its CVSS.

The writing discipline that gets things fixed is not stylistic; it is structural. Two audiences, two documents, one data set, no hedged language anywhere. I treat the report as a decision instrument that must still be producing decisions six months after delivery, and I design every section backward from that requirement.

## Where reporting actually fails, mechanism by mechanism

The dominant failure is the buried lede. The finding body opens with the payload, the reader parses six lines of request syntax before learning that an unauthenticated endpoint exposes subscriber records, and by the time the impact statement appears the executive reader has moved on. Every finding I write opens with one sentence of business impact in plain language: what is exposed, for whom, and what an attacker does with it. The payload comes after, as proof, not as introduction.

The second failure is hedging. "This could potentially allow an attacker to" is the sentence that gets a finding disputed, deferred, or deleted. Either the test demonstrated it or the finding is not ready: if the demonstration is incomplete, the honest form is a separate weakness observation with the verification gap stated, not a vulnerability with conditional language. Clients lose trust in the whole report when one finding fails validation on their side, and hedged findings are precisely the ones that fail.

The third failure is one document serving two audiences: the remediation team needs reproduction steps, exact versions, and fix guidance; leadership needs themes, asset counts, and a resourcing decision. Merging them produces a document both audiences skim, which is functionally a document nobody reads.

## The executive brief as a budget-conversion device

I cap the executive brief at one page and three themes, and I accept that most executives will read only that page -- the constraint is the design requirement, not a limitation. Each theme states the business exposure, the number of affected assets, the trend versus previous engagements, and the single decision leadership needs to make. The skeleton fits on one page and forces the discipline:

```
THEME 1: External authentication is the recurring entry point
  Exposure: 4 findings, 2 internet-facing; trend: unchanged since 2025
  Decision: fund SSO/MFA consolidation this quarter (owner: IAM)
THEME 2: Subscriber data paths lack object-level authorization
  Exposure: 3 findings, one unauthenticated; trend: new this cycle
  Decision: appoint API platform owner, 2-week fix window
THEME 3: Remediation velocity is healthy on owned assets
  Exposure: 82% of prior findings closed and retested
  Decision: none required -- record and move on
```

Themes are architectural, not per-finding: "external authentication is the recurring entry point across four findings" is a theme; a CVE list is not. I write the brief last, after the finding bodies, because writing the bodies forces the precision the summary needs, and I test every sentence against one question: could a non-technical decision-maker act on this sentence alone?

The executive brief is not a summary of the report -- it is the device that converts findings into budget. A technically perfect report with a weak brief produces no change, because the person who controls the remediation money never reaches the finding bodies. The brief is where the engagement's actual ROI is decided, and I spend disproportionate effort there for exactly that reason.

## Finding anatomy: impact, proof, fix, in that order

Each finding body follows a fixed anatomy. One-line business impact. Affected assets. Severity with the CVSS vector exposed so the scoring is arguable rather than opaque:

```
ID:      AUTH-2026-03
Impact:  An unauthenticated attacker can retrieve subscriber PII
         from the self-care API without valid credentials.
Vector:  CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N  (7.5 High)
Assets:  selfcare-api.corp.example (prod), 2 staging mirrors
Repro:   GET /api/v2/subscribers?msisdn=<any>  -> 200, full record
         (no Authorization header; session check absent from route)
Fix:     1h -- add auth middleware to route (owner: API team)
         1d -- object-level authorization + audit log of reads
Owner:   API platform team (selfcare); fix verified in retest window
```

Reproduction steps are written so a client engineer can confirm the finding without the report author present -- that is the test of whether the finding survives handoff, because most findings are validated by someone who never spoke to the tester. Severity is stated with modifiers: a critical on an internet-facing system and a critical on an internal-only tool are different resourcing conversations, and saying so in the finding prevents the severity dispute before it starts. For split-ownership assets -- the managed-hosting case, the third-party component -- I state who owns the fix as part of the finding, because "who fixes this" disputes kill more remediations than technical disagreements ever have.

The point underneath: the finding format is a negotiation-prevention mechanism. Every ambiguity you resolve in the template is a dispute you do not have in the remediation meeting.

## CVSS as a conversation, not a verdict

What actually happens when a client disputes a 7.5? If all they have is the number, the dispute is political -- and numbers bargained under pressure teach the client that every severity is negotiable. I use base scoring with the vector published in the finding, and I treat the vector as the beginning of a conversation rather than the end of one. The vector exposes which assumptions drive the score -- attack vector, privileges required, user interaction, scope -- and clients can challenge the assumption instead of the number, which makes severity disputes technical instead of political.

Environmental modifiers belong to the client: a high finding on a system with no sensitive data is their call to downgrade; a medium on a crown-jewel system is theirs to raise; both calls require the base vector on the table. What I refuse is scoring by feel or negotiation. The trade-space I hand clients explicitly:

| Report provides | Client owns | Where the decision happens |
|---|---|---|
| base score + vector | environmental modifiers | remediation meeting |
| reproduction + affected assets | internal exposure context | asset owner review |
| fix options by effort | prioritization against roadmap | SLA/policy |
| retest evidence | acceptance, signed by name | risk register |

Teams that score defensively -- inflating to survive triage -- burn the same credibility as teams that score low to seem reasonable. The vector is the neutral artifact that lets both sides be right about their own half of the judgment: I own the base score, the client owns the environment, and the remediation decision happens where the two overlap.

## Trends, retests, and the negative finding

A single report is a snapshot; a reporting discipline is a measurement program. I keep finding identifiers stable across engagements so the client's risk register can track each finding's lifecycle -- introduced, verified, remediated, regression-tested -- and the retest section states explicitly what was retested, what was confirmed fixed, and what regressed. Regressions get called out prominently, because a remediated finding that reappears is evidence about the client's change-control process, not just a bug.

I also report what was not found at the theme level: an engagement that found no SQL injection across the estate is meaningful information about the estate's ORM discipline, and saying so makes the next engagement's baseline comparable. Silence on a theme invites the assumption it was not tested; the scope-of-review statement answers that assumption directly.

## Deliver it in a room

The delivery debrief changes behavior more than any template edit. A report delivered by email and a report walked through in a forty-five-minute session with the fix owners in the room produce different remediation rates for identical text -- I have watched the difference across my own engagements, and the walked-through reports get fixed faster, every time. The report is the artifact, but the delivery is the intervention.

One pattern keeps repeating in my own archive: the reports that drove the most change were not the longest. Fewer findings, deeper chains, each tied to a named owner and one concrete control. A twenty-five-finding report gets skimmed; a seven-finding report with a convincing kill chain gets a budget line. Editing down takes longer than writing, and it is the highest-value hour in the engagement.

A security report is not a record of what you found -- it is an instrument that must still be producing decisions six months after delivery, and if it is not, the writing failed, not the testing.

---

**Hasan Adibara** -- Pentest Team Lead (MTN Irancell), Red Team Operations, Web & Network Penetration Testing. PTES / OWASP / MITRE ATT&CK.
