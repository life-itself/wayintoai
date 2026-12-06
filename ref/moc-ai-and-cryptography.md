---
created: 2026-12-03
tags: [moc, cryptography, post-quantum, pqc, security, ai-discovery, elliptic-curves]
---

# MOC: AI and cryptography

Map of Content for AI doing real cryptography: finding answers to old puzzles, discovering attacks, and the security response. For AI used in attacks generally, see [[moc-ai-cyber-attacks]].

## The short version

In 2026 AI models went from helping with cryptography to discovering things in it. By December the NSA was telling national security systems to move to post-quantum cryptography immediately, citing private disclosures from AI companies.

## Timeline

| Date | Entry | What happened |
| --- | --- | --- |
| 16 Oct 2026 | [[anthropic-ecdsa-curve-origins\|Claude traces the NIST curve seeds]] | A 29-year mystery about where the P-256 curve constants came from, solved by a model in under half an hour. Not a break. |
| 30 Nov 2026 | [[claude-lattice-cryptography-papers\|Claude's four lattice papers]] | Quasi-polynomial quantum algorithms for module lattice problems behind post-quantum crypto, all theorems Lean-checked. "Galactic": not practical against ML-KEM or ML-DSA. |
| 2 Dec 2026 | [[nsa-post-quantum-advisory\|NSA: move to post-quantum now]] | NSA cites "recent discoveries" disclosed by AI companies. Filippo Valsorda reads it as 256-bit elliptic curves likely broken or weakened; Cloudflare's CEO: "Do not ignore this", and calls post-quantum "maybe more appropriately called post-AI". |

## Themes

1. **Discovery, not just assistance.** Models now find results that experts had missed for years.
2. **Classical breaks, not only quantum.** The worry used to be future quantum computers. AI may get there first, on ordinary computers.
3. **Disclosure goes to governments first.** Labs disclosed privately to the US government; the public gets advice, not details.

---

*Grows as more AI cryptography results land. Related: [[moc-ai-cyber-attacks]], [[moc-ai-security-incidents]].*
