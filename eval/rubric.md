# Evaluation Rubric

## Overview

Minimal Verifiable Evaluation (MVE) for the Interview-to-PRD Agent.
Test set: **6 transcripts × 3 runs each = 18 total evaluations**.

## Layer 1: Insight Extraction Quality

| Criterion | Score 1 (Poor) | Score 3 (Good) | Score 5 (Excellent) |
|---|---|---|---|
| **Grounding** | Pain points lack quotes | Most have quotes | Every pain point has verbatim quotes |
| **Coverage** | Misses obvious pain points | Captures main points | Captures explicit + implied needs |
| **Severity** | Random severity labels | Reasonable severity | Severity matches frequency + emotion |

## Layer 2: Feature Recommendation Quality

| Criterion | Score 1 | Score 3 | Score 5 |
|---|---|---|---|
| **Diversity** | All 3 features are variations of same idea | 2 distinct + 1 similar | 3 meaningfully different approaches |
| **Traceability** | No link to insights | Generic links | Each traces to specific pain points + quotes |
| **Gradient** | No effort gradient | Partial gradient | Clear conservative → ambitious ordering |

## Layer 3: PRD Usability

| Criterion | Score 1 | Score 3 | Score 5 |
|---|---|---|---|
| **Actionability** | Vague requirements | Mostly specific | All requirements testable, priorities clear |
| **Evidence grounding** | No interview evidence | Some evidence cited | Every claim traces to interview data |
| **Scope clarity** | No boundaries | In-scope listed | In-scope AND out-of-scope clearly defined |

## Scoring

- **Per-run score**: Sum of 9 criteria (range 9–45)
- **Per-transcript score**: Average of 3 runs
- **Pass threshold**: Average ≥ 30/45 (67%) across all 6 transcripts
- **Consistency**: Std deviation across 3 runs ≤ 5 for each transcript

## Test Case Selection Guidelines

Aim for diversity in your 6 test transcripts:

1. **Clear signal** — Interviewee clearly states problems and desires
2. **Noisy signal** — Interviewee is verbose, wanders off-topic
3. **Minimal signal** — Short transcript, few explicit pain points
4. **Contradictory signal** — Interviewee contradicts themselves
5. **Domain A** — A domain you know well (e.g., education, social)
6. **Domain B** — A domain you know less well (e.g., healthcare, finance)
