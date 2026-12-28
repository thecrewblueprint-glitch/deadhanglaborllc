# Production Audit — deadhanglaborllc.com
**Date:** December 28, 2026 · **Auditor:** Muse (at the owner's order) · **Scope:** full site + repository, reviewed as an employer-facing handout to accompany the owner's resume
**Site repo:** `thecrewblueprint-glitch/deadhanglaborllc` (main @ 757f86f5) · **Work branch:** `work/site-review-fixes`
**Method:** every page read live on Dec 28, 2026; repo contents listed and cross-checked against the owner's verified business packet (resume, OSHA 30 record, LLC/license documents, signed Crew One and Guardian agreements, CRM). Read-only — nothing on the live site or main was changed.

---

## Verdict

The site is honest, well-written, and accurate in almost everything it claims — it never overclaims, publishes no rates, and its skills match the owner's real booking history. As an employer handout it is **usable today, with three fixes that matter**: the OSHA credential link is dead, the two-week minimum contradicts how the owner actually gets booked, and the About page is one employer behind. Details and severity below.

---

## 1. Accuracy cross-check (site claim vs. verified record)

| Site claim | Verified record | Result |
|---|---|---|
| OSHA 30 Construction, card issued Oct 17, 2026 | OSHA 30 Construction completed Oct 17, 2026 (360training) | ✅ Match |
| "Building shows since 2024" / started as a local hand in 2024 | Work calendar history begins May 29, 2024 | ✅ Match |
| Skills: staging/structures, scaffold & decking, load-in/out, LED video walls, lighting, audio support, follow spot & RoboSpot, set changes | Owner's booking skills: staging/carpentry, LED/video walls, lighting/spotlight ops/robo spot | ✅ Match |
| Current contract work: Island Productions, started Nov 8, 2026 | Resume/packet: Island Productions from Nov 8, 2026 | ✅ Match — but incomplete (see F3) |
| Available nationwide, U.S. travel with arrangements agreed in advance | Owner's circuit is nationwide | ✅ Match |
| No rates published anywhere | Rates live in signed agreements (Crew One $23/hr; Stacks $35/hr) and are negotiable | ✅ Correct practice |
| No rigging offered or implied ("under qualified direction," "as trained, assigned, and authorized") | Rigging is not a service the owner offers | ✅ Match — language is carefully non-overclaiming throughout |

## 2. Findings

### HIGH

**F1 — The OSHA credential link is dead.**
The repo carries `credentials/osha-30.html` and `credentials/osha-30.pdf` (412 KB), but both URLs return **404 on the live site** (checked Dec 28, 2026). This is the single most employer-relevant asset on the domain — the page a booker would use to verify the OSHA 30 — and anything pointing to it (including the Deadhang dashboard's Company page) lands on a dead page. Whether the cause is a deploy gap or the `.htaccess` protection added in the Dec 11, 2026 "protect public website artifact" commit, the effect is the same: verification fails at the moment an employer tries it.

**F2 — The two-week minimum contradicts the owner's actual booking pattern, and the site states it four times.**
Contact page ("Minimum engagement is two weeks"), Services page (corporate section), and the FAQ twice ("Two-week minimum… I focus on longer engagements, with a two-week minimum"). The owner's verified history is 503 work days (May 2024–Dec 2026) built predominantly on single-day and short calls through labor companies. As a handout, this is the one element that can actively cost calls: a labor coordinator with a two-day arena call will read it and move on. If the intent is "direct touring contracts: two-week minimum; labor-company calls: no minimum," the site must say exactly that.

### MEDIUM

**F3 — About page is one employer behind.**
"Current Contract Work" lists only Island Productions. The packet also shows **Stacks Logistics, started Dec 3, 2026** — a current, higher-rate relationship ($35/hr, 4-hr minimum) that strengthens the page and isn't there.

**F4 — No resume on the site.**
For the handout use case, the pairing is manual: the employer gets a resume from one channel and a website link from another, and the site itself offers no resume download and no single credentials page. A `/resume.pdf` (or a working credentials page that carries resume + OSHA card together) closes the loop: one link an employer can open, verify, and file.

**F5 — No insurance / COI statement.**
Nothing on the site mentions insurance or certificates of insurance. Bookers request COIs routinely, and the owner has COI deadlines on his own books for January 2027. One accurate line — once coverage is current — ("insured; COI available on request") answers the question before it's asked. Do not publish until the underlying coverage is verified current.

**F6 — Portfolio is photos only; no text credits list.**
The portfolio page's text layer is its (excellent) trademark/no-endorsement disclaimer and nothing else — no written list of festivals, venues, tours, or employers. Employers skim text, and search engines index it. A plain credits list (event/venue, role, year — drawn from the verified work log: 544 dated records) would make the portfolio work as a handout, not just a gallery. Photo loading itself was not verifiable in a text-level audit.

### LOW

**F7 — Sitemap is stale.** `sitemap.xml` lastmod dates are 2026-10-02, roughly three months behind the site's December state; the contact page is marked changefreq "yearly." Minor SEO hygiene; refresh on the next edit round.

**F8 — Email is not copyable.** The contact email renders as a protected link, not readable text — a booker cannot copy-paste the address out of the page. The 24–48-hour response promise is good; the friction is in reaching the inbox.

**F9 — No social links in page text.** No Instagram/Facebook links appear in the extracted text of any page (footer icon links, if present, don't expose text). The owner's Instagram is where his current work photos live; a text-visible link costs nothing.

**F10 — Repo carries non-site material.** The website repo's root holds `.claude.zip`, several asset zips (`css.zip`, `js.zip`, `gallery-7.zip`, `festival-11.zip`, `portfolio-3.zip`, `about-teaser.zip`), `AGENTS.md`, `CLAUDE.md`, and a `docs/` folder alongside the site files. Not employer-facing through the website itself, but untidy if the repo is ever linked or made public. (Repo visibility was not confirmed in this audit.)

## 3. Employer-handout fitness

**What an employer gets in 60 seconds:** who he is, what he does, that he's OSHA 30 certified, that he travels nationwide, and how to reach him. The voice — plain, specific, "I ask instead of guessing" — is the site's strongest asset; it reads like the person his stewards already know.

**What the handout packet should be** (once F1–F4 are fixed): resume PDF + this site + the working OSHA verification page. The site supports the resume well — consistent dates, consistent skills, no contradictions an employer could catch — which is exactly what a handout is for.

**What not to hand out yet:** the credentials URL, until F1 is fixed and verified live.

## 4. Fix list (mapped to the work branch `work/site-review-fixes`)

1. **F1:** Diagnose and restore the credentials page + PDF on the live site; verify both URLs return 200 before anything links to them.
2. **F2:** Rewrite the minimum-engagement language site-wide (4 spots): two-week minimum scoped to direct touring/corporate contracts; labor-company and day calls explicitly welcome.
3. **F3:** Add Stacks Logistics to About → Current Contract Work (started Dec 3, 2026).
4. **F4:** Add the resume as a site download (and/or fold it into the restored credentials page).
5. **F5:** Add the COI line once coverage is verified current — owner's call on timing.
6. **F6:** Add a text credits list to the Portfolio page from the verified work log.
7. **F7–F9:** Sitemap refresh, email as readable text, social links in the footer — one cleanup pass.
8. **F10:** Owner's call — archive the non-site files out of the repo root, or leave.

*Audit ends. No fixes have been applied; all work waits on the owner's word, on the work branch, with main untouched until he merges.*
