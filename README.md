# Security reporting: the report is a decision instrument, not a record

A client CFO once asked me, ten minutes into a debrief, which page she was supposed to sign. That question taught me more about reporting than any style manual. The report is the only artifact most stakeholders will ever see of an engagement, and it is where technical excellence either becomes remediation or becomes shelf-ware. After twelve years and hundreds of reports -- including operator engagements where findings went to regulators -- my position is simple: a finding that is not acted on was not reported well, whatever its CVSS.

The writing discipline that gets things fixed is not stylistic; it is structural. Two audiences, two documents, one data set, no hedged language anywhere. I treat the report as a decision instrument that must still be producing decisions six months after delivery, and I design every section backward from that requirement.

## Where reporting actually fails, mechanism by mechanism

The dominant failure is the buried lede. The finding body opens with the payload, the reader parses six lines of request syntax before learning that an unauthenticated endpoint exposes subscriber records, and by the time the impact statement appears the executive reader has moved on. Every finding I write opens with one sentence of business impact in plain language: what is exposed, for whom, and what an attacker does with it. The payload comes after, as proof, not as introduction.

The second failure is hedging. "This could potentially allow an attacker to" is the sentence that gets a finding disputed, deferred, or deleted. Either the test demonstrated it or the finding is not ready: if the demonstration is incomplete, the honest form is a separate weakness observation with the verification gap stated, not a vulnerability with conditional language. Clients lose trust in the whole report when one finding fails validation on their side.

The third failure is one document serving two audiences: the remediation team needs reproduction steps, exact versions, and fix guidance; leadership needs themes, asset counts, and a resourcing decision. Merging them produces a document both audiences skim, which is functionally a document nobody reads.

## Decision half-life: the mental model that sizes everything

The frame I use to organize the whole craft is **decision half-life**: every report contains a fixed number of decisions it can trigger, and each one decays from the moment of delivery -- so the writing job is to front-load the durable decisions and stop spending pages on things that will be moot before anyone reads them. The decay curves differ wildly by content type. A remediation decision ("fund SSO consolidation") has a half-life measured in budget cycles, and the executive brief exists to carry it. A reproduction step has a half-life measured in sprints: the endpoint gets patched, and by week six the proof text describes a system that no longer exists -- which is exactly why the finding must be validated as still-true at delivery. A CVSS vector is nearly decay-free -- it describes the flaw's structure, not the environment -- which is why it is the element I am most comfortable being referenced a year later. The reports still cited at the eighteen-month mark are not the longest, they are the ones whose durable elements (severity logic, architectural themes, fix economics) carried the weight while the perishable elements aged out. The model also prices the write-up window: every day between last verification and delivery is decay accumulating against the report's credibility, which is why my rule is re-verification within the final week.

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

Themes are architectural, not per-finding: "external authentication is the recurring entry point across four findings" is a theme; a CVE list is not. I write the brief last, after the finding bodies, because writing the bodies forces the precision the summary needs, and I test every sentence against one question: could a non-technical decision-maker act on this sentence alone? The executive brief is not a summary of the report -- it is the device that converts findings into budget.

## Forks in the road: what goes in, what gets cut

The writing decisions start long before the document, and the first fork is the one that wrecks more reports than any other. **Fork one: you have twenty-two findings and the client expects a big report.** The tempting move is to include everything -- the work happened, it is real, volume reads as thoroughness. That is the wrong turn, and the arithmetic explains why: executive attention is one page, remediation capacity is a handful of items per team per month, and a twenty-two-finding report delivered to a client who closes three is a 14 percent conversion rate; a seven-finding report with a kill chain that drives six fixes converts at 86 percent. The right move is the cut: findings fold into themes, low-severity noise moves to an appendix, and the report argues for the decisions it can actually win. **Fork two: a finding reproduced once, unreliably.** The tempting move is to write it as a vulnerability with soft language, keeping the credit while hedging the risk. Wrong turn: hedged findings are the ones that fail on the client's side, and one failed validation taxes the credibility of every other number in the document. The right move is the weakness-observation category -- stated gap, stated uncertainty, no severity claim. **Fork three, at delivery: the client asks you to soften a finding that embarrasses a team.** The tempting move is a wording compromise to protect the relationship. Wrong: the first negotiated sentence sets the exchange rate for every future report. The right move is to hold the vector and offer environmental downgrades through the agreed process instead. The forks share one rule: every temptation at report time trades a long-term instrument (credibility) for a short-term relief, and the trade is always worse than it looks in the moment.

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

Reproduction steps are written so a client engineer can confirm the finding without the report author present -- that is the test of whether the finding survives handoff, because most findings are validated by someone who never spoke to the tester. Severity is stated with modifiers: a critical on an internet-facing system and a critical on an internal-only tool are different resourcing conversations, and saying so in the finding prevents the severity dispute before it starts. For split-ownership assets, I state who owns the fix as part of the finding, because "who fixes this" disputes kill more remediations than technical disagreements ever have.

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

## What the report costs, and what that buys

Reporting has a cost accounting, and the numbers justify spending more on less. My own time splits roughly: testing fifty percent, write-up thirty percent, delivery and retest twenty percent -- and the thirty percent is where most teams try to save, which is exactly backwards, because the write-up is the only part the client's organization actually consumes. A finding body that survives handoff costs two to four hours to write (reproduction from a clean environment, impact drafting, fix options with effort estimates, owner identification); a finding written in forty minutes that generates a dispute costs the client-side far more in meetings, and disputes compound -- each unresolved one taxes the reception of the next. The delivery debrief has its own return: forty-five minutes with the fix owners in the room measurably raises remediation rates on identical text. The one place I cut cost deliberately is volume: editing twenty-two findings down to seven takes longer than writing them, and it is still the highest-value hour of the engagement, because the document is judged by decisions produced per page, not by pages per finding.

## Where reports fail in the wild, and the recovery

Failures at reporting time have recognizable shapes. **The finding is stale by delivery -- the endpoint was patched during the write-up window.** You notice when the final-week re-verification fails. Wrong recovery: ship anyway with a note. Right recovery: re-test, re-date, and if the flaw class persists elsewhere, rewrite the finding against its current location. **The client disputes a severity in the room.** Wrong recovery: cave to keep momentum. Right recovery: walk the vector -- ask which metric they dispute, AV, AC, PR -- and re-score only the metric they can actually argue; most disputes dissolve when the abstraction becomes a field. **The executive brief gets forwarded without the finding bodies.** Wrong recovery: write a longer brief. Right recovery: accept it -- the brief was designed to survive alone. **Retest requests arrive months late, against a changed environment.** Wrong recovery: retest and silently re-baseline the finding. Right recovery: scope it as a fresh validation with its own date, because a retest of a stale finding against a moved environment is a new piece of evidence wearing an old label. The pattern across all four: reporting failures present as drafting problems but are staleness or authority problems, and the fix is always to re-establish what is true and who owns the call.

## Trends, retests, and the negative finding

A single report is a snapshot; a reporting discipline is a measurement program. I keep finding identifiers stable across engagements so the client's risk register can track each finding's lifecycle -- introduced, verified, remediated, regression-tested -- and the retest section states explicitly what was retested, what was confirmed fixed, and what regressed. Regressions get called out prominently, because a remediated finding that reappears is evidence about the client's change-control process, not just a bug. I also report what was not found at the theme level: an engagement that found no SQL injection across the estate is meaningful information about the estate's ORM discipline. Silence on a theme invites the assumption it was not tested; the scope-of-review statement answers that assumption directly.

## Deliver it in a room

The delivery debrief changes behavior more than any template edit. A report delivered by email and a report walked through in a forty-five-minute session with the fix owners in the room produce different remediation rates for identical text -- the walked-through reports get fixed faster, every time. The report is the artifact, but the delivery is the intervention.

One pattern keeps repeating in my own archive: the reports that drove the most change were not the longest. Fewer findings, deeper chains, each tied to a named owner and one concrete control. A twenty-five-finding report gets skimmed; a seven-finding report with a convincing kill chain gets a budget line. Editing down takes longer than writing, and it is the highest-value hour in the engagement.

A security report is not a record of what you found -- it is an instrument that must still be producing decisions six months after delivery, and if it is not, the writing failed, not the testing.

## The honest counterargument: the strongest alternative is the continuous dashboard -- and it measures motion, not risk

The dashboard's promise is real: every finding, its age, its owner, its trend, visible daily. What it measures is motion -- tickets opened, closed, aging -- and motion is not risk. A register full of aging mediums and one quietly worsening exposure looks healthier on a dashboard than a register with two sharp findings being worked properly. The executive brief's defense is that it takes a position: this is the risk, here is the decision required, here is the deadline. They can coexist with a division of labor: the dashboard feeds the brief, and the brief decides what the dashboard must watch more closely. The failure mode is the merge -- a slide deck that is a dashboard screenshot with adjectives, which is what most security reporting becomes under time pressure. The test is simple: after the brief, did a decision change? A brief that informs without deciding was a dashboard with better typography, and the fix is not better writing but sharper asks -- every brief names its decision, its owner, and its expiry, or it is not ready to ship.

## A full walk-through: one finding from raw evidence to signed remediation

Follow the finding and each conversion it must survive. (1) Evidence -- a request pair proving cross-tenant read, stored with hashes in the engagement store; proof, not risk. (2) Draft -- impact first (whose data, how much, how fast to exploit), then the minimal proof, then the fix; the CVSS number is not the headline, because the headline is what the remediation owner reads first. (3) Triage -- would this survive the client's own engineer re-running it? Findings that fail go back, not forward; the retest rate is the QA metric nobody brags about but everyone needs. (4) The brief -- the top finding earns one slide: the impact sentence, the proof image, the ask with owner and deadline. (5) The room -- the brief is delivered live; the questions it generates are the real deliverable, and each becomes a follow-up with an owner, written down before the meeting ends. (6) The decision -- the client accepts the ask with a date; the finding moves to accepted-remediation and the date enters the retest queue. (7) The loop -- the retest replays the original request pair; a 403 closes the finding with the artifact attached, and the latency metric updates. Seven conversions, and the ones that fail in practice are 3 and 5 -- which is why this file spends its advice there rather than on slide design.

## Actor tiers on the same weakness

An unexamined pipeline ships every scanner output as a finding; the client's engineers learn to ignore the report, and the real findings drown in the noise they funded. A disciplined team enforces the evidence bar and the decision-focused brief; their reports are shorter and their remediation latency measurably lower, because attention is the scarce resource and the format respects that. Detection of reporting failure is meta: the remediation-latency trend later in this file is the instrument, and a rising trend is the report format's failure, not the client's.

## Detection artifact: the remediation-latency drift report

```text
# report_artifact: remediation-latency drift report
# intent: measure whether reporting actually converts to fixes
DATA:      findings register: severity, publish date, accept date, fix date,
           retest date, reopened flag
METRIC-A:  median days publish->accept, by severity, per quarter
METRIC-B:  median days accept->verified-fix, by severity, per quarter
METRIC-C:  reopened-after-retest rate, by finding class
ALERT-A:   METRIC-B rising two quarters straight -> the ask format or the
           ownership is failing; interview three remediation owners
ALERT-B:   METRIC-C > 10% on one class -> the evidence bar or the fix is
           wrong for that class; revisit the report template section
OUTPUT:    one page, trended, delivered WITH the executive brief, not after
```

The report measures the reporter as much as the client, which is why it belongs in the same room.

## What I would hunt next

Two threads. First: question-mining -- the questions asked in the delivery room are the highest-signal feedback the reporting process receives, and they vanish unless transcribed; a lightweight practice of logging questions and their follow-ups would build a corpus of what executives actually need, which would slowly rewrite the brief template with evidence instead of opinion. Both are habits with a spreadsheet's budget, and both compound.

## Proof of concept

`v5-poc/security-reporting-executive-brief-poc.py` computes the remediation-latency drift report from a findings register: median publish-to-accept and accept-to-verified-fix days by severity, reopened-after-retest rate by class with the 10 percent ALERT-B line, and the trend rule that fires ALERT-A when accept-to-fix rises. `--selftest` injects a late-year slowdown and requires ALERT-A to fire:

```
$ python security-reporting-executive-brief-poc.py --selftest
remediation-latency drift report
metric A: median publish->accept (days)   metric B: median accept->verified-fix

  high    A=  55.0  B=  80.0   n=5
  medium  A=  10.0  B=  21.0   n=2

reopened-after-retest rate by class
  idor     50%  (n=2)  ALERT-B: revisit report template for this class

metric B trend: 50.0 -> 91.0 days
ALERT-A: accept->fix rising two periods straight; interview three remediation owners before the next brief
selftest OK: injected slowdown tripped ALERT-A
```

Against your own register the same shape appears; a rising B trend is the report format failing, not the client.

## The lab

`v5-lab/security-reporting-executive-brief-lab.yml` runs the analyzer in a no-network Python container over the embedded fixture, or over `register.json` if you export your findings register next to it. The expected-values contract of the drift report is preserved: it goes to the people who can fix the funnel, not a manager's inbox.

---

**Hasan Adibara** -- Pentest Team Lead (MTN Irancell), Red Team Operations, Web & Network Penetration Testing. PTES / OWASP / MITRE ATT&CK.

## Beyond the method

### Where the method runs out
Finding-writing craft is the known skill; the senior surface is *narrative integrity across audiences* — the technical report, the executive brief, and the board deck must be the same truth at three resolutions, and the senior failure is the executive summary that says less than the findings or says something the findings do not. At scale the deliverable is a decision document: every brief answers "what should the reader decide," and if no decision is pending, the brief has no reader.

### Past the playbook
Two disciplines past the craft: *the impact-chain discipline* (every finding's business impact traced to a concrete scenario the client's own estate and data make real — "could lead to data breach" is the sound of a writer who did not finish the analysis), and *the remediation-negotiation stance* (write the fix the client's architecture can actually adopt, mark the ideal-versus-acceptable versions, and pre-answer the engineering pushback in the finding text — the senior report anticipates the meeting that will discuss it). The advanced validation is the acceptance test: does the client act, and does the action match what was written?

### Hand-offs
The finding templates live here alongside `pentest-report-templates`; the scoring vocabulary is `cvss-scoring-guide`; the QA loop pairs with `security-team-leadership`; the governance consumption is `nist-csf-mapping-playbook`.
