# Binary subarrays in cyclic difference schemes: Conjecture 2.16 of Niu, Lei and Tian

Zenodo: [doi.org/10.5281/zenodo.25423830](https://doi.org/10.5281/zenodo.25423830). Note (version 2): [PDF](paper/Fong-NLT-Conjecture-2.16.pdf), [LaTeX source](paper/Fong-NLT-Conjecture-2.16.tex). Lean 4 proof by Matthew Fong (Tonbridge School, Tonbridge, UK), December 2026.

**Source.** X. Niu, J. Lei and Z. Tian, *New results on nested orthogonal arrays*, [arXiv:2612.25934](https://arxiv.org/abs/2612.25934), Conjecture 2.16.

The conjecture: for every odd s ≥ 5 there is a D₃(s², 4, s) whose development contains an OA(8, 4, 2, 3), giving an optimal NOA((s³, 8), 4, (s, 2), 3). `P044.main_theorem` proves it in Lean for every odd s ≥ 5.

- For 5 ≤ s ≤ 73 it uses `P044B.main_theorem`, which has explicit certificates for every order.
- For s ≥ 75 it builds the required orthomorphism of ℤ/s by reversing and swapping eight intervals.
- The note uses the same interval construction for every odd s ≥ 5 except 5, 7, 9, 13, 21 and 29, and lists those six orders separately. `python3 paper/check_tables.py` checks every table in the note for all orders up to 900.
- The two symbols of the OA(8, 4, 2, 3) may differ from column to column, as the conjecture allows.

## Related work

The Omega Institute's `trureturing` project has also announced a proof of this conjecture for every odd s ≥ 5, in [issue 45240](https://github.com/the-omega-institute/trureturing/issues/45240), opened on 17 December 2026. We have not seen the proof itself, and we make no claim of priority.

## What is checked

Every push runs [`.github/workflows/lean.yml`](.github/workflows/lean.yml), which builds `Problems/P044.lean` and `Problems/P044B.lean` against a pinned Mathlib, confirms that the files contain no `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `unsafe` or `opaque`, checks that `P044.main_theorem` and `P044B.main_theorem` use only `propext`, `Classical.choice` and `Quot.sound`, and re-checks the compiled proofs with `leanchecker`.

## Build it yourself

```bash
git clone https://github.com/matthewfongappdev-lgtm/nested-oa-binary-subarrays
cd nested-oa-binary-subarrays
lake exe cache get
lake build
bash scripts/check.sh
```

Lean `v4.37.0-rc2`, Mathlib commit `bdc725ffaa1df8a7d6e06c6ea92c75b5b98ffe96`.

## How the result was found

The result was found with an automated pipeline in which large language models (OpenAI GPT and Anthropic Claude models) proposed problems, wrote proofs, reviewed each other's work and produced this Lean formalisation. The author designed the pipeline, selected the problems and made all judgement calls. No result relies on trusting a model: the theorems are machine-checked.
