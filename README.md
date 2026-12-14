# EGFR Binder Design

Nineteen de novo binder designs against human EGFR, submitted to **Challenge 1 of the
2026 Anthropic × Adaptyv Protein Design Competition**. Sequences were generated through LLM-guided design; the ESMFold2 and ProteinMPNN
figures below come from Proteinbase's automatic evaluation, run after upload.

Wet-lab validation is run by Adaptyv Bio; results are expected to publish openly on
Proteinbase in early 2027.

## The challenge

Challenge 1 asked for a **conditional** EGFR binder — affinity alone was explicitly not
the bar. Three objectives had to be met together:

1. **Affinity.** Bind the extracellular region of human EGFR, ideally at a functional
   epitope such as domain III (the site targeted by cetuximab and panitumumab).
2. **Cross-reactivity.** Also bind mouse EGFR, so one molecule could carry from mouse
   models into human studies.
3. **pH selectivity.** Bind at pH 6.5 — the acidity of the tumour microenvironment — and
   show no detectable binding at pH 7.4, so healthy tissue is spared.

Designs were measured by SPR in four conditions: human EGFR at pH 6.5 and 7.4, and mouse
EGFR at pH 6.5.

## Approach

The competition tests whether AI can drive protein design end to end. This submission
takes that premise directly: sequences were composed through LLM-guided design using
helical heptad-repeat rules rather than by running a diffusion-based backbone generator,
then filtered on structure-prediction confidence.

Two structural strategies were submitted in parallel:

- **De novo helical miniproteins** (13 designs, 60–92 aa) — three- and four-helix
  bundles built from heptad patterning.
- **Nanobody-format binders** (6 designs, 119–122 aa) — designs on an immunoglobulin
  framework with engineered CDR loops.

Each strategy was submitted across a histidine titration. The `h` number in every design
name is its engineered histidine count, 0 to 3 — histidine's imidazole pKa sits near
6.0–6.5, so it carries charge at pH 6.5 and is largely neutral at pH 7.4, which is the
mechanism the challenge's pH objective calls for. The zero-histidine designs are the
control arm: no switch is expected there.

### Naming

```
eg3-mb3s-h2-05
    |   |  |  +-- design index
    |   |  +----- engineered histidine count (h0-h3)
    |   +-------- scaffold: mb3s / mb3 / mb4 = 3- or 4-helix bundle, nb = nanobody
    +------------ challenge 1, EGFR domain III
```

## Designs

| Design | Proteinbase ID | Length | Class | Fold | ESMFold2 pLDDT | ProteinMPNN score |
|---|---|---|---|---|---|---|
| `eg3-mb3s-h2-06` | `vast-jaguar-reed` | 60 | Miniprotein | Mainly Alpha | 71.5 | 2.15 |
| `eg3-mb4-h3-14` | `jade-shark-snow` | 92 | Miniprotein | Mainly Alpha | 68.2 | 2.22 |
| `eg3-mb4-h1-23` | `rapid-orca-jade` | 92 | Miniprotein | Mainly Alpha | 67.3 | 2.03 |
| `eg3-mb3s-h3-13` | `shy-bison-bronze` | 60 | Miniprotein | Mainly Alpha | 65.1 | 2.44 |
| `eg3-mb3-h0-09` | `misty-crane-ember` | 70 | Miniprotein | Mainly Alpha | 63.4 | 2.41 |
| `eg3-mb4-h0-21` | `golden-raven-pearl` | 92 | Miniprotein | Mainly Alpha | 63.3 | 2.17 |
| `eg3-mb4-h1-07` | `vast-hawk-pearl` | 92 | Miniprotein | Mainly Alpha | 60.8 | 2.18 |
| `eg3-mb3s-h2-05` | `misty-lion-lava` | 60 | Miniprotein | Mainly Alpha | 59.9 | 2.63 |
| `eg3-mb4-h2-26` | `lunar-panda-ice` | 92 | Miniprotein | Mainly Alpha | 58.8 | 2.45 |
| `eg3-mb4-h3-29` | `steady-cobra-vine` | 92 | Miniprotein | Mainly Alpha | 58.7 | 2.31 |
| `eg3-mb4-h2-08` | `golden-otter-willow` | 92 | Miniprotein | Mainly Alpha | 58.1 | 2.22 |
| `eg3-mb4-h1-24` | `lunar-bat-stone` | 92 | Miniprotein | Mainly Alpha | 57.7 | 2.31 |
| `eg3-mb4-h0-11` | `rough-quail-lava` | 92 | Miniprotein | Mainly Alpha | 57.6 | 2.44 |
| `eg3-nb-h1-15` | `deep-cat-ivy` | 120 | Nanobody | Mainly Beta | 84.8 | 1.31 |
| `eg3-nb-h2-16` | `green-panther-ice` | 120 | Nanobody | Mainly Beta | 83.8 | 1.33 |
| `eg3-nb-h3-19` | `azure-kiwi-onyx` | 121 | Nanobody | Mainly Beta | 83.4 | 1.38 |
| `eg3-nb-h3-20` | `swift-tiger-reed` | 119 | Nanobody | Mainly Beta | 82.0 | 1.41 |
| `eg3-nb-h0-18` | `vast-crow-cypress` | 122 | Nanobody | Mainly Beta | 81.9 | 1.32 |
| `eg3-nb-h2-17` | `crimson-goat-maple` | 121 | Nanobody | Mainly Beta | 81.7 | 1.44 |


## Reading the numbers

The two strategies separated sharply on structure-prediction confidence:

| | n | ESMFold2 pLDDT | ProteinMPNN score |
|---|---|---|---|
| Nanobodies | 6 | 81.7 – 84.8 (mean 82.9) | 1.31 – 1.44 |
| Miniproteins | 13 | 57.6 – 71.5 (mean 62.3) | 2.03 – 2.63 |

The nanobodies fold confidently and score well under ProteinMPNN, which is expected — they
sit on a natural immunoglobulin framework that structure predictors have seen extensively.
The de novo helical bundles are far less confident: twelve of thirteen fall below the pLDDT
70 mark usually treated as the floor for a trustworthy prediction. That gap is the honest
headline of this submission — composing a helical bundle from heptad rules through a
language model produces sequences that predictors do not confidently fold, at least without
a diffusion backbone to design onto.

The isoelectric point rises with histidine count within each family, the expected signature
of added protonatable groups. The fold column also reports what ESMFold2 predicted rather
than what was intended: three designs built as four-helix bundles came back as three
helices, and one as two.

These are **monomer-level** metrics. The evaluation pipeline reports `esmfold2_iptm` as 0
across every design, so none of these numbers speak to the predicted binding interface —
only to whether the designed chain folds as intended on its own. Whether anything binds
EGFR, cross-reacts with the mouse ortholog, or switches with pH is a question only the
wet-lab data can answer.

## Repository contents

```
data/designs.csv   19 submitted designs: sequences, Proteinbase IDs,
                   and the full evaluation record for each
summarize.py       prints the design table and per-class metric summary
```

```bash
python summarize.py
```

## Status

| | |
|---|---|
| Submitted | October 2026 |
| Designs | 19 |
| Wet-lab validation | In progress at Adaptyv Bio |
| Results | Expected early 2027, published openly on Proteinbase |

## Links

- [Challenge 1: conditional EGFR binder](https://proteinbase.com/competitions/anthropic-adaptyv-2026/challenges/egfr)
- [Anthropic × Adaptyv Protein Design Competition](https://proteinbase.com/competitions/anthropic-adaptyv-2026)

## Epitope reference

Domain III of EGFR, the epitope targeted here, is resolved in the cetuximab complex
PDB [1YY9](https://www.rcsb.org/structure/1YY9) and the panitumumab complex
PDB [5SX4](https://www.rcsb.org/structure/5SX4). The competition target construct is the
EGFR extracellular region, UniProt [P00533](https://www.uniprot.org/uniprotkb/P00533),
residues 25–645.
