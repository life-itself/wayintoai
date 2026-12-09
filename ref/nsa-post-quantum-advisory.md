---
created: 2026-12-03
author: NSA
newsletter: weekly
tags: [nsa, cryptography, post-quantum, pqc, security, elliptic-curves, ai-discovery, cloudflare, anthropic, openai, google]
newsletter_sent: 2026-12-09
newsletter_url: https://wayintoai.com/weekly/2026-w50
---

# NSA tells national security systems to move to post-quantum cryptography now, citing AI discoveries

On 2 Dec 2026 the NSA told operators of US national security systems to "immediately accelerate the transition to post-quantum cryptography", because "Frontier SI companies" had privately disclosed "recent discoveries" that affect cryptography in use today. The best reading so far is that AI has found a classical (non-quantum) weakness in 256-bit elliptic curves.

> **Rufus's note (2026-12-03):**
> Major news: a move to post-quantum crypto that implies some major AI break in existing cryptography.

![NSA advisory](https://screenshotit.app/https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)

## Links

- **NSA press release** (2 Dec 2026): https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
- **Best explainer**: Filippo Valsorda, "What to make of the NSA advisory": https://words.filippo.io/nsa-advisory/
- **Cloudflare CEO Matthew Prince** (3 Dec 2026): https://x.com/eastdakota/status/2128329678633287903
- **Industry joint statement** (Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle, SpaceX): https://x.com/Cloudflare/status/2128329287031800088 and https://www.anthropic.com/news/joint-statement-post-quantum-cryptography
- **Coverage**: [heise](https://www.heise.de/en/news/NSA-warns-of-AI-discoveries-Military-urged-to-switch-to-post-quantum-now-11547427.html), [Gizmodo](https://gizmodo.com/nsa-urges-immediate-encryption-upgrades-following-discoveries-by-ai-companies-2000848325), [CSO Online](https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html)

## What the NSA said

- National security systems should "immediately accelerate the transition to post-quantum cryptography (PQC)".
- The trigger: "Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries" that affect "some cryptographic systems currently in use". This threat sits "alongside the existing concerns about quantum computing".
- It names no companies and no broken algorithm. A companion advisory lists what is not approved and should be inventoried: elliptic curves other than P-384 and P-521, EdDSA, DSA, old Diffie-Hellman groups and pairing-based cryptography.
- A same-day joint statement from the White House cyber office (ONCD), NSA and CISA is calmer: the advances "do not present an immediate and widespread threat", but industry and government should upgrade quickly.

## Filippo Valsorda's reading

Valsorda, a leading cryptography engineer, reads between the lines:

- 256-bit elliptic curves (P-256 and Curve25519, i.e. X25519 and Ed25519, which secure most of the web and messaging) are "likely broken or significantly weaker than we thought".
- RSA and P-384 "might be fine as an interim solution".
- The post-quantum standards ML-KEM and ML-DSA are "doing fine". Move to them "ASAP", e.g. hybrid X25519MLKEM768 for key exchange.
- This is about a classical attack found by AI, not a quantum computer: the NSA treats quantum as a separate, existing concern.

## Cloudflare's CEO: "Do not ignore this"

Matthew Prince, quoting the industry joint statement:

> Do not ignore this. Do not underestimate it. Yes, we were briefed on something. Yes, it's a big deal. No, we can't give you all the details yet. But it is urgent to move encrypted systems to post-quantum (maybe more appropriately called post-AI) standards.

"Post-AI" is the key phrase: the threat is AI, not quantum computers. The joint statement he quotes, from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle and SpaceX, says they "strongly support the guidance issued by the U.S. government" to move to post-quantum algorithms.

## Why interesting

This is the first time a government security agency has changed cryptography policy because of what AI found. It follows a run of AI cryptography results: Claude tracing the NIST curve seeds in October ([[anthropic-ecdsa-curve-origins]]), and Anthropic publishing four lattice cryptography papers on 30 Nov that it says an internal research Claude model discovered ([[claude-lattice-cryptography-papers]]). The NSA has not said which discovery prompted the advisory.

If Valsorda is right, the encryption behind most HTTPS, SSH, Signal and WhatsApp traffic needs replacing now, not over the next decade. And "harvest now, decrypt later" applies: traffic recorded today may be readable once the attack is known.

## Caveats

- Nothing is publicly confirmed as broken. The "256-bit curves are weak" claim is Valsorda's inference.
- The NSA page blocks automated fetching; NSA quotes here are as reported by Valsorda, Gizmodo and CSO Online.

## Related

- [[moc-ai-and-cryptography]]
- [[anthropic-ecdsa-curve-origins]]
- [[moc-ai-cyber-attacks]]
- [[moc-ai-change-of-heart]]
