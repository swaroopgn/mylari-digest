*Edition #11. Window: 2 to 9 December 2026. Every number below comes from the linked source.*

This week's theme: **know your crossover.** The University of Freiburg finds that fine-tuning a small model overtakes prompting it at about 50 labels; Universidad Torcuato Di Tella measures when a laptop-trained adapter becomes cheaper than a frontier API, and what it costs when labels change; Roblox tests multimodal decision models against fixed-head classifiers on 85 marketplace tasks; Scale AI shows decision models are lenient judges without a reference, while Ashoka University finds one matches physicians when it grades against a checklist; and the University of Stavanger shows that in document extraction, everything that failed a check was written by the model. Five items made the cut, plus one companion study.

## 1. When Does Fine-Tuning Overtake Prompting? An Accuracy and Cost Analysis of Small Language Models on Narrow Tasks

**Urs Spiegelhalter, Jörg K. H. Franke, Frank Hutter (University of Freiburg, ELLIS Institute Tübingen, Prior Labs)** · arXiv, 3 Dec 2026 · [arXiv:2612.05231](https://arxiv.org/abs/2612.05231)

**What they did.** A matched comparison of three in-context learning (ICL) selection strategies (all samples, CV-greedy, RAG), LoRA fine-tuning with a 27-configuration per-task hyperparameter search, and the automatic prompt optimizer GEPA. 17 narrow tasks in seven categories (function calling, classification, text extraction, format following, text modification, code, PII redaction), Qwen3 0.6B, 1.7B and 4B-Instruct-2507, budgets of 5 to 200 labeled samples, a fixed 300-sample test set, two seeds. Costs priced on an NVIDIA A6000 at $1.09 per hour, single-task serving with merged adapters.

**Key results.**
- ICL gains largely saturate by **25-50** examples, whatever the selection strategy. On 4B, picking the best examples from a pool of 200 barely beats a random 10.
- LoRA keeps improving across the whole range and, averaged over the suite, overtakes every ICL strategy at about **50 labeled samples**; on 4B its lead is only reliably above zero from **100**.
- Task type shifts or reverses the ordering: at 200 samples LoRA leads the best non-LoRA method by **66.6 points** on 0.6B (text modification), while format following favours prompting.
- GEPA was not competitive in their configuration and never cost-optimal.
- At a 2% accuracy tolerance, LoRA becomes the cost-optimal method at about 50 samples whether the deployment serves 1,000 or 100,000 queries: data budget, not traffic, decides.
- At 50 or more samples, one fixed LoRA setting (8 epochs, learning rate 1e-4, batch size 2) lands within **1-4 points** of the per-task oracle.

**Caveats.** One model family; 14 of the 17 tasks use template-like synthetic data without label noise or drift, which may favour fine-tuning; no measurement of capability loss after fine-tuning.

**Why it matters.** For a narrow metadata or tagging task on a small model, budget for about 50-100 labels and a LoRA run before investing more in prompt engineering, and plot both curves on your own task.

## 2. Where Self-Hosted Fine-Tuning Overtakes Frontier In-Context Learning: A Measured Crossover on a Bounded Classification Task

**Gaston Besanson (Universidad Torcuato Di Tella)** · arXiv, 2 Dec 2026 · [arXiv:2612.03778](https://arxiv.org/abs/2612.03778) · code: [besanson/icl-vs-ft](https://github.com/besanson/icl-vs-ft)

**What he did.** Short-answer classification with a small share of entity extraction, filtered from OpenOrca. LoRA adapters on three 8B-class open models (Llama-3.1-8B-Instruct, Qwen2.5-7B-Instruct, Llama-3.1-Nemotron-Nano-8B) trained with MLX on one MacBook Pro (M4 Max, 128 GB), against Claude Sonnet 5.5 reading reference manuals of 4k to 64k tokens. Measured accuracy, training energy, serving time, per-query price with and without prompt caching, and behaviour after labels change.

**Key results.**
- The Llama adapter trained in **6.1 hours** using **191 Wh**, and got **814 of 949** classification items right. The frontier model with the 4k manual got **805** (paired difference +0.9 points, 95% interval -1.4 to +3.3).
- Without the manual the frontier model got 746 right; with only its seven formatting rules, 765. That rules-only prompt was below the provider's caching minimum, so it cost more per request than the cached full manual.
- At full laptop utilization the adapter recovered its machine cost after **4,255 queries** against the cached manual, and 7,333 against the no-document arm. A dedicated server at 1% utilization never crossed over.
- Growing the manual from 4k to 64k tokens gave no aggregate classification gain on 200 matched items while cached cost rose **7.6x**.
- Median time to first token: **0.38 s** adapter, **1.44 s** frontier.
- Label drift: when two labels swapped meaning in 7 of 35 recurring tasks, the adapter kept the old label on **83-88%** of changed records. The frontier model adopted the new labels on 79-83% of changed records in two draws (50% in a third) but lost 1 to 9 points on unchanged records.

**Caveats.** One bounded task and one frontier model; hardware price, tariff and two of three serving throughputs are assumptions, marked as such.

**Why it matters.** A small fine-tuned classifier can match a frontier model with a good manual and pay for itself fast, but only while labels are stable. If your taxonomy changes faster than you retrain, price in the retraining.

## 3. Many Decisions, One Interface: Evaluating and Adapting Multimodal Decision Models for Industrial Classification

**Zhengxiang Wang (Stony Brook University) and colleagues at Roblox, University of Wisconsin-Madison, Texas A&M University and McGill University** · arXiv, 4 Dec 2026 · [arXiv:2612.08250](https://arxiv.org/abs/2612.08250)

**What they did.** Three open-weight multimodal decision models from Cloudflare's Clef family (Clef-27B, Clef-Flash-9B, Clef-omni-30B-A3B) on 85 private operational classification tasks across three surfaces of a 3D avatar marketplace (items, avatar renders, search queries), covering taxonomy, attributes, safety, quality and intent. Zero-shot versus LoRA adaptation per surface, compared with the same Qwen3.5-9B backbone as a frozen probe or a LoRA-trained fixed-head classifier, on one H200.

**Key results.**
- Zero-shot gives useful coverage; surface-level adaptation improves at least **80 of 85** tasks for every model.
- At matched scale, the adapted decision model beats the same backbone used as a frozen probe or a LoRA fixed-head classifier. Adapted Clef-27B, Clef-Flash-9B and Clef-omni exceed the 9B fixed-head baseline on 72, 60 and 33 tasks by point estimate.
- Answering the whole schema in one pass reduces amortized latency **7-11x** versus one call per question, and raises mean score.
- When the task set is fixed, fixed-head classifiers stay within **1.6 points** while cutting batch-size-one latency **2.9-8.6x**.

**Caveats.** Private tasks and data; one platform; weaknesses remain on rare labels.

**Why it matters.** Decision models are a strong shared interface when the questions keep changing; a fixed-head classifier is still the cheaper serving choice when they don't.

## 4. Decision Models Are Fast but Lenient Judges

**Soham Dan, Yuan Li, Daniel Yue Zhang, Yuan Xue (Scale AI)** · arXiv, 7 Dec 2026 · [arXiv:2612.12159](https://arxiv.org/abs/2612.12159)

**What they did.** Compared answer selection (multiple choice) with response verification (judging a candidate answer with reasoning) on mathematics, reading comprehension and symbolic reasoning, for decision models (Jev, a Decisions API, the open Kev) and gpt-6-luna with and without reasoning.

**Key results.**
- On 97 questions every closed setting answered correctly as multiple choice, Jev rejected only **63.4%** of incorrect responses, gpt-6-luna with reasoning **93.7%**.
- Rewording the judging prompt, showing the answer options, or removing the reasoning steps did not substantially help. With a trusted reference answer, all four judges rejected more than **90%** of incorrect responses.
- Even with a threshold chosen afterwards to maximize balanced accuracy, Jev reached 75.2% against 89.2% for gpt-6-luna with reasoning.
- The open Kev discriminated better than its Qwen base but gave more lenient default verdicts.

**Caveats.** Reasoning-style tasks, not content labeling; thresholds tuned in hindsight are an upper bound.

**Why it matters.** Strong classification does not make a reliable verifier. If a decision model judges your pipeline's outputs, give it a reference and measure false acceptances at your operating point.

**Companion study: System One Decision Models Match or Outperform Large Language Model Judges in Physician-Validated Rubric Grading at a Fraction of the Cost.** Anirudh Gangadharan and colleagues (CRASH Lab and Koita Centre for Digital Health, Ashoka University) · arXiv, 5 Dec 2026 · [arXiv:2612.09244](https://arxiv.org/abs/2612.09244). Seven decision models and two LLM judges graded **8,496** physician-written rubric items across 180 simulated doctor-patient conversations on 10 rare diseases. Jev 1.14 agreed with physicians on **98.0%** (95% CI 97.7-98.3) against **94.0%** for Gemini 3.8 Flash; grading everything cost **$0.21** against **$15.00**, and took 11 against 130 seconds per conversation. Read together with the Scale AI paper: a judge with a concrete checklist to check against is a different job from a judge asked "is this right?"

## 5. From PDF Drilling Reports to a Trusted Database: Stage-by-Stage Evaluation of Local Language Models against Sensor Records and Engineer Labels

**Hamed Sahebi, Dan Sui (University of Stavanger)** · arXiv, 5 Dec 2026 · [arXiv:2612.09022](https://arxiv.org/abs/2612.09022)

**What they did.** A pipeline that turns public drilling PDFs from three Utah FORGE geothermal wells into a queryable database on a laptop with an 8 GB GPU. Fixed-layout tables and printed codes are read by word position, vector charts by parsing the drawing, and only free text, variable layouts and raster figures go to Qwen3-8B and Qwen2.5-VL-7B; a rule layer then gives each value a trust verdict. Each stage is scored against a reference the pipeline did not produce.

**Key results.**
- On six reports labeled blind by a drilling engineer, **92.9%** of 591 fields were correct; casing and mud tables, read by code, were correct on every field; the activity class reached 62.5%.
- Against sensor records, parsing the chart read **98.5%** of 1,075 values correctly; the best vision-model route **47.2%**.
- All **53** values that failed or contradicted a check were written by the LLM; none read by code did.
- A tool-using agent answered 52 engineering questions with a mean score of 0.43, and 0.57 with thinking mode and an answer checker (p = 0.07).

**Caveats.** Three wells, six blind-labeled reports; the trust layer has no recall figure, so errors inside unchecked values remain unknown.

**Why it matters.** In extraction pipelines, route anything with a fixed structure to deterministic code and keep the small model for free text. Tag model-written values so checks know where to look.

## Also noted

- **REAL: A Rubric- and Evidence-driven Agentic Labeling Framework for Search Relevance** (Yuansu Hao and colleagues; Kuaishou Technology, Harbin Institute of Technology; arXiv, 2 Dec 2026): agents gather evidence, judge, review low-confidence labels and propose rubric updates; up to 10.7 points accuracy over the strongest baseline on four datasets, and in an online A/B test on Kuaishou search ads +1.11% revenue and 3 points fewer bad cases in the top 8. [arXiv:2612.03806](https://arxiv.org/abs/2612.03806)
- **SensiDiff: Distilling Structured Text Comparison into Encoder Models** (Jannis Vamvas, Michelle Wastl, Rico Sennrich; University of Zurich; arXiv, 3 Dec 2026): distill LLM annotations of cross-lingual differences into encoders, then fine-tune on in-domain labels; the best encoder reaches 86-96% of the teacher's accuracy, but cross-domain transfer remains hard. [arXiv:2612.05725](https://arxiv.org/abs/2612.05725)
- **Evaluating Jev for LLM Moderation and Cascaded Guardrails** (Tugrahan Karakadioglu, Deniz Ozcan; Huawei Turkey R&D Center; arXiv, 4 Dec 2026): about 9 F1 points above Llama Guard 4 on English harm classification, below Qwen3Guard strict on responses by 6.1; a cascade sending about a fifth of prompts to Qwen3Guard adds 1.8 F1; at the default threshold it flags 63.7% of benign OR-Bench-Hard-1K prompts. [arXiv:2612.07408](https://arxiv.org/abs/2612.07408)
- **Classify by Position, Not by Label: Deploying an LLM Pipeline to Make US Early Learning Standards Machine-Readable** (Emily Cheyne; EdTech Co.; arXiv, 8 Dec 2026): one cheap call infers each document's depth map, then every element is classified by position; recall 1.000 at every level in the recorded run, about $4 per state document, and deployment lessons such as computing database keys in code, not with the LLM. [arXiv:2612.13280](https://arxiv.org/abs/2612.13280)
- **The Mismeasure of Toxicity: Most Published Scores Cannot Be Identified, Reproduced, or Validated** (David Hartmann and colleagues; TU Berlin, Weizenbaum Institute, University of Bremen, Hasso Plattner Institute and others; arXiv, 8 Dec 2026): of 21,729 toxicity-instrument uses in 8,215 papers, only 11.3% are identifiable by version; Perspective's German scores fell by 0.32 since 2024 without a version change. Log the classifier version next to every score. [arXiv:2612.13623](https://arxiv.org/abs/2612.13623)

## Patterns this week

**Know your crossover.** Fine-tuning a small model beats prompting it at about 50 labels (Freiburg), and a laptop-trained adapter can match a frontier model and pay for itself in a few thousand queries (Di Tella). **Stability decides.** The adapter ignores label changes that a frontier model picks up from its manual; a fixed task list favours a fixed-head classifier, a changing one favours a decision model (Roblox). **Give judges something to check against.** Without a reference, decision models accept too many wrong answers (Scale AI); with a physician checklist, one matched physicians at a fraction of an LLM judge's cost (Ashoka). **Let code read what code can read.** Every value that failed a check came from the model (Stavanger).
