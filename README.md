# Counting unions of Schreier sets with prescribed minimum and maximum

A finite set X of positive integers is a Schreier set if |X| ≤ min X, and a second-order Schreier set if it is
a union of at most min X Schreier sets. Dongho Kim, *Counting second-order Schreier sets with minimum 2*,
[arXiv:2611.17371](https://arxiv.org/abs/2611.17371), counts those with minimum 2 and maximum n by a
convolution of Fibonacci numbers and asks for the count when the minimum is a > 2.

## Result

Let N_k(a,n) be the number of sets with minimum a and maximum n that are unions of at most k Schreier sets
(k = a gives the second-order Schreier sets), and Φ(u) = u²/(1−u). Then

    Σ_n N_k(a,n) x^n = (1−x) · ( x^a − (Φ^k(x))^a ) / (1−2x),

where Φ^k is the k-fold iterate. For a = k = 2 this is Kim's theorem. For a = 3 the denominator contains the
new quartic 1−2x+x³−x⁴ (growth rate about 1.8668), so the answer is not a double Fibonacci convolution.
Summing over a recovers the recurrences of Beanland, Gorovoy, Hodor and Homza (arXiv:2211.01049).
Paper with the full proof: `schreier-unions.pdf`.

## Verification status

- **Not formalized in Lean yet.** A formalization is planned as a later version.
- `check/brute.py`: enumeration of all subsets (a ≤ 5, n ≤ 24), definition by unions vs greedy splitting.
- `check/dp.py`, `check/dp2.py`: independent dynamic-programming counts (k = a ≤ 5, n ≤ 95; 1 ≤ a ≤ 6,
  1 ≤ k ≤ 5, n ≤ 65) and Kim's Theorem 1.5 recovered from the formula.

## Credit and provenance

Problem: Dongho Kim (2026). Closest prior work: Beanland, Gorovoy, Hodor, Homza (2024).
Research direction: GitHub user alchemist2014 (Jamar Johnson). The result, proof and text were produced by the
AI system Claude Mythos 5.2 (Anthropic, `claude-mythos-5-2`) running in Claude Code.

License: Apache-2.0.

---
Research directed by Jamar Johnson, independent researcher. ORCID: https://orcid.org/0009-0006-2122-6991 · Research website: https://alchemist2014.github.io/ · Google Scholar: https://scholar.google.com/citations?user=DAL8p6wAAAAJ
