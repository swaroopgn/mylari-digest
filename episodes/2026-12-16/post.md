*Edition #12. Window: 9 to 16 December 2026. Every number below comes from the linked source.*

This week's theme: **look at the whole record.** The Austrian AI institute OFAI distills catalog query planners and finds the student learns alternatives without the guards that keep them valid; NetEase Cloud Music replaces two search stacks with one self-hosted 4B model and tunes only the expansion field; Kharkiv shows that token scores from one greedy call pick wrong extracted records for review better than four extra samples; Karabuk University sends only the least confident prompts from a 152M encoder to a decision model; and ÉTS Montréal shows that token-level coverage can hide the fact that no complete field is covered. Five items made the cut.

## 1. Distilling Small Query Planners for Catalog Search: What Should the Training Data Contain?

**Tamas Madl, Stephanie Gross, Brigitte Krenn (Austrian Research Institute for Artificial Intelligence, OFAI, Vienna)** · arXiv, 13 Dec 2026 · [arXiv:2612.21192](https://arxiv.org/abs/2612.21192)

**What they did.** An industry-research collaboration with a hospitality software provider. They distilled teacher queries, mostly from Kimi-K3, into LoRA adapters on Qwen3.5-9B and Qwen3.8-27B that turn natural-language requests into a proprietary catalog query language over 781 accommodation records. Recipes were frozen and tested on a sealed set of 400 new requests with source-backed labels, with a pre-registered test, three training seeds and an expert-adjudicated label audit. A fixed deterministic rewrite layer can be applied to the planner's query at serving time.

**Key results.**
- Distillation raises exact result-set accuracy by **9.4 points** at 9B (from 39.0% to 48.4%) and **6.1 points** at 27B (48.2% to 54.3%). The 27B student is within half a point of a frontier API model (Sol, 54.8%).
- Training on public Spider SQL instead of catalog queries raises the 27B base by 3.5 points but lowers the 9B base by 5.8.
- Training the 27B student on queries that spell out catalog-specific alternatives, such as searching every field that may hold a place name, did not help. The student wrote the expanded form in **255 of 400** test queries, but in **127 of the 199** cases that needed a guard it left the guard out. An unguarded expansion matches every record whose text mentions the place, and the additive rewrite layer cannot remove it.
- Deleting those expansions before the rewrite rules recovers most of the losses and makes it the most accurate 27B student (**68.45%** with the layer, against 66.0% for the 27B student).
- At 9B, adding the alternatives with rules at serving time complements distillation and widens the lead over the base from 9.4 to **14.0 points**.
- Serving on one NVIDIA GB10 workstation: with the layer, the 9B student reaches 60.0% at about a quarter of the 27B student's GPU time, and a ternary 27B student reaches 66.9% from 6.9 GiB of weights.
- In development, preference training on hard negatives never beat a supervised continuation, and in one five-fold run it lowered accuracy by 3.9-4.8 points.

**Caveats.** One commercial catalog and one proprietary query language; the planner is meant for product integration but has not been evaluated in production; test requests are LLM-generated, not live traffic. On another provider's larger catalog the 27B student scored below its base.

**Why it matters.** Checking a teacher output by execution shows the whole answer is right, not that a student learns its interdependent parts together. Design training targets and serving rules together, and test them together.

## 2. One Model, Two Query Worlds: Unifying Keyword and Natural-Language Query Understanding at NetEase Cloud Music

**Huiyun Liu, Zhongtian Hua, Cuirong Sun, Hanrui Wang, Zhongqian Xie (NetEase Cloud Music; Zhengzhou University)** · arXiv, 10 Dec 2026, revised 14 Dec 2026 · [arXiv:2612.16518](https://arxiv.org/abs/2612.16518)

**What they did.** Main Search serves hundreds of millions of short keyword queries a day through a BERT-based pipeline; the natural-language interface MusicMind used external LLMs that were slow and weak on long-tail music entities. OneModel, a self-hosted Qwen3.5-4B-Base model, does intent, structured constraints, core keywords and multi-path semantic expansion in one schema for both. Training has three stages: music-domain continued pretraining on 2.73B tokens built from catalog metadata; a probe-guided curriculum that, after one epoch, upsamples hard examples and downweights suspected label noise (low gold-token probability with low entropy); and field-isolated GRPO that runs generated expansions against the production index, rewards post-search consumption, and masks updates to expansion tokens with a guardrail penalty against core-parsing drift. Served INT4 with vLLM.

**Key results.**
- Offline, continued pretraining plus curriculum fine-tuning lifts Main Search intent accuracy from **87.63%** (deployed BERT) to **93.20%**.
- Field-isolated GRPO raises expansion consumption coverage from 13.68% to **19.65%** while keeping core parsing stable.
- In a 14-day online A/B test, Main Search CTR rose **0.32%** overall and **3.30%** on broad queries. Live INT4 inference averages 196.52 ms, against 3.63 ms for the BERT parser; offline precomputation and caching absorb this on head and repeat traffic.
- MusicMind effective consumption rate rose from **28.37%** to **33.81%** (19.18% relative), and latency fell from 1-2 s to about 500 ms.

**Caveats.** One platform and one domain; the gain from each stage is shown in ablations, not independently replicated.

**Why it matters.** A production account of one small model taking over two interfaces, with the RL stage fenced off so that improving one output field does not damage the others.

## 3. Detecting errors in intent-and-slot extraction by small local language models with single-pass token scores

**Oleksandr Kholodniak, Oleksandr Prokhorov (National Aerospace University "Kharkiv Aviation Institute")** · arXiv, 15 Dec 2026 · [arXiv:2612.23581](https://arxiv.org/abs/2612.23581) · code: [kholdrex/llm-extraction-review](https://github.com/kholdrex/llm-extraction-review)

**What they did.** Compared run-time signals for sending wrong intent-and-slot records to review: schema and ontology rule checks, disagreement (the share of four sampled replies that differ from the greedy record), and token probabilities. First study: Qwen2.5-3B, Gemma 3 4B and Qwen2.5-7B on 1,000 MASSIVE requests. Replication, with protocol and decision rule published before its runs: Qwen2.5-7B and Granite 4.1 3B on the 700 SNIPS test requests and 500 further MASSIVE requests.

**Key results.**
- The models chose the annotated intent for 85.5-88.7% of requests, but only **52.9-60.9%** of records matched the annotation in full.
- The field score, the negative log-probability of the least probable intent or slot token of the greedy reply, reached AUROC **0.80-0.83** for detecting wrong records, against **0.60-0.69** for disagreement. In the replication it was ahead by 0.17-0.20 AUROC in all four comparisons.
- The four samples repeated the greedy record for **59-71%** of wrong records in the replication, so agreement had nothing to measure, and the samples roughly tripled latency per request.
- Rule checks were precise (96.5-99.2% of flagged records were wrong) but caught only 14.1-25.9% of wrong records.
- At a 30% review budget, the field score caught **30-62 more** annotation mismatches per 1,000 requests than disagreement in the replication, yet left **22-28%** errors among accepted records. At 10%, no difference was resolved.
- Summing the field-token scores ranked errors slightly better than taking the worst token. Removing the label "JSON:" before each example answer nearly eliminated text outside the record on Qwen2.5-3B and Gemma 3 4B; under strict parsing, Gemma 3 4B's record accuracy would fall to 0%.

**Caveats.** Short English voice-assistant requests, four checkpoints, one machine; the replication was run by the first author. Correctness means agreement with the annotation, and review was assumed to be perfect.

**Why it matters.** For routing extraction output to review, log-probabilities from the single greedy call beat extra samples, but a review score only ranks records; set thresholds on your own data.

## 4. Confidence-Routed Cascades From Encoders to Large Language Models for Fast Detection of Unsafe and Jailbreak Prompts

**Abdulazeez Mohammed, Narin Bilal, Buse Yaren Kazangirler, Alimata Olabissi, Dini Zinatou, Ammar Mohammed (Karabuk University)** · arXiv, 15 Dec 2026 · [arXiv:2612.24715](https://arxiv.org/abs/2612.24715)

**What they did.** A two-stage guardrail cascade: UltraBERT-150M (152M parameters), fine-tuned on ToxicChat, scores every prompt locally and defers only its least confident prompts to JEV, a closed decision model queried zero-shot through an API. The deferral threshold is set by a validation budget.

**Key results.**
- With a 10% validation budget, about **8%** of ToxicChat test prompts go to JEV. The cascade reaches F1 **83.5** (single encoder) and **84.8** (ensemble), above UltraBERT alone (**79.8**) and matching or exceeding JEV alone (**81.0**).
- Random routing with the same number of JEV calls barely changes F1 (79.9), so the gain comes from the confidence signal.
- Mean latency falls from 256.7 to 38.7 ms per prompt, **6.6 times** lower, and API calls fall about 13 times.
- On 1,097 JailbreakBench attack prompts, the encoder alone detects 61.3%; 43% are deferred without retuning and detection rises to **83.2-85.9%**.
- Out of domain, JEV alone stays more accurate. On XSTest the cascade trails JEV by 17.7 F1, and on GCG and DSN suffix attacks it detects only 57-61%, against JEV's 94-95%, because the encoder is confidently wrong.
- Deferral rose from 8% to 25-39% on unfamiliar data, so the running deferral rate works as a drift signal.

**Caveats.** The encoder is fine-tuned on ToxicChat while JEV is zero-shot, which favours the encoder in domain. Latencies are from one laptop and one network. JEV is closed and may change.

**Why it matters.** A cheap encoder plus a stronger remote model can beat either alone, but only for errors the encoder knows it makes. Watch the deferral rate, and add training data for attack styles the encoder never saw.

## 5. CaliDoc: Calibrated Field-Level Risk and Annotation Auditing for Document Information Extraction

**Mohammed Hamdan, Mohamed Cheriet (Synchromedia Laboratory, École de Technologie Supérieure, Montréal)** · arXiv, 11 Dec 2026 · [arXiv:2612.17853](https://arxiv.org/abs/2612.17853)

**What they did.** Conformal prediction for document key information extraction is usually checked at the token or first-token level. They make the complete field the unit: conformal risk control on a max-token span score bounds the expected fraction of missed fields per document, with no retraining of the LayoutLMv3-Large extractor. The same calibrated threshold drives a boundary-escape test that asks whether missed fields cluster at span edges. Four English receipt and form datasets: SROIE, CORD, FUNSD and WildReceipt.

**Key results.**
- On SROIE, the tagger reaches **89.8%** token coverage at a 90% target, yet **none of the 420** gold field spans is fully covered, because the background class (84% of tokens) dominates marginal calibration.
- Field-level risk control lifts full-span coverage on SROIE from **0.000 to 0.909**, with prediction sets 10% larger. CORD is the weakest case: span CovGap improves only from 42.3 to 33.3 points, at 3.2 times the set size.
- The boundary-escape test flags SROIE's ADDRESS and COMPANY fields and none of the 16 eligible field types on the three cleaner datasets. After repair, the test no longer rejects.
- The span-level view also exposed a schema bug in their own CORD pipeline that silently relabeled 5.04% of tokens as background while the model still showed a micro-F1 of 95.92.

**Caveats.** The guarantee bounds an average over documents, not each document. Fields with short spans cannot be audited this way, and real-data validation of the audit rests on one defective corpus.

**Why it matters.** Measure reliability on the object your pipeline actually delivers. When token-level and field-level behaviour disagree, check the annotations.

## Also noted

- **Measuring Rare Events with LLM Judges: Challenges and Practical Mitigations** (Sanket Bhat, Taha Bahadori; Amazon; arXiv, 11 Dec 2026): in an illustrative base case, uncertainty about events the judge missed is over 99% of sampling variance, giving a 37% relative standard error despite a million scored items, and nominal 95% intervals cover prevalence only 26% of the time. Pooling eight weeks of unflagged reviews cuts the relative standard error from 36.6% to 13.3%. [arXiv:2612.19275](https://arxiv.org/abs/2612.19275)
- **Evidence-Gated Lifecycle Decision Framework for LoRA Adapter Ecosystems** (Joyita Chakraborty, Arpita Kundu, Ashutosh Kumar, Sudhir Kakumanu; LTM Ltd.; arXiv, 12 Dec 2026): usage, overlap and drift nominate CREATE, MERGE, RETIRE, SPLIT or KEEP, but a change is allowed only if it passes per-capability quality gates. Low usage nominated one adapter for retirement, but it failed the replacement gates, so the framework returned KEEP despite lower modeled cost. Usage and timing are simulated. [arXiv:2612.19570](https://arxiv.org/abs/2612.19570)
- **Prompt Optimization for Decision Models** (Benjamin Jacob Bodner; independent researcher; arXiv, 14 Dec 2026): writing one sentence per option gains 3.5 points over bare names; on top of that, six prompt optimizers add from 0.02 (MIPROv2) to 5.3 points (ReAPO), pooled over 5,035 held-out items. On Banking77, none of four extra optimizers beat the one-line start on fresh items. [arXiv:2612.23206](https://arxiv.org/abs/2612.23206)
- **From Judge Scores to Assurance Evidence: Correcting and Reporting LLM-as-a-Judge Metrics** (Max Rizzuto and colleagues; BABL AI, LMU Munich; arXiv, 15 Dec 2026): raw judge pass rates are biased and their intervals ignore judge error. Reanalyzing JailbreakBench, a judge-reported 34.0% attack success rate for GPT-4 corrects to 27.0% (95% CI 15.1% to 39.0%). [arXiv:2612.25066](https://arxiv.org/abs/2612.25066)
- **Benchmarking Discriminative Fine-Tuning vs. Generative In-Context Prompting for Nepali Named Entity Recognition on the EverestNER Corpus** (Ujjwal Nepal, Samir Khanal; arXiv, 10 Dec 2026): fine-tuned XLM-RoBERTa reaches 90.01% strict entity F1 after 17.9 minutes on one commodity GPU, against 69.01% for the best prompted LLM, Llama 3.3 70B. [arXiv:2612.16916](https://arxiv.org/abs/2612.16916)

## Patterns this week

**Look at the whole record.** A distilled planner can copy part of a correct query and drop the guard that makes it valid, so test the model together with its rules (OFAI). One small self-hosted model can serve two search interfaces if the training updates are fenced off from core parsing (NetEase). One greedy call's token scores pick wrong records for review better than four extra samples, but they rank records rather than fix them (Kharkiv). A small encoder can hand only its unsure prompts to a bigger model, except when it is confidently wrong (Karabuk). And a coverage number measured on tokens can hide failures on whole fields (ÉTS).
