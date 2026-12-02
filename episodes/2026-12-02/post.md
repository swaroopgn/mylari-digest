*Edition #10. Window: 25 November to 2 December 2026. Every number below comes from the linked source.*

This week's theme: **model labels teach the task, human labels correct it.** Damien Riquet finds that a few dozen gold labels only pay off in a second training stage; Ben-Gurion University mixes Llama pseudo-labels with bought human labels to move a hate speech classifier to a new dataset; Holmusk and KKT Technologies show expert-reviewed model drafts match manual annotation for clinical extraction, and that FP8 holds quality where NVFP4 does not; Bielefeld and Göttingen test 16 typed decision models on churn intent; and an independent audit finds the Laya decision model confident but not calibrated. Five items made the cut.

## 1. A Few Good Labels: Mixing Silver and Gold

**Damien Riquet (Hornetsecurity)** · driquet.info, 26 Nov 2026 · [driquet.info](https://driquet.info/a-few-good-labels/) · part 4 of his "Classifying Text Locally" series (code: driquet/local-classification, `experiments/silver-and-gold`)

**What he did.** Same task as part 3: file 2026 arXiv papers into one of eight computer science categories from title and abstract. Silver labels: Decider 27B's probabilities on an 8,000-paper pool (right 78% of the time). Gold labels: the authors' categories for 8 to 2,000 of those papers (simulated annotation, about 45 seconds per abstract). Student: Ettin-68M on an Apple M5 laptop, graded on 2,000 gold test papers, three runs per point. Three ways to use gold: swap it in at the same weight, upweight it 10x in one training, or two stages (silver student, then fine-tune on gold alone at learning rate 1e-5 for 10 epochs).

**Key results.**
- References: silver only **78.5** macro-F1; all 8,000 gold **84.0**.
- Same weight: a few hundred gold labels change nothing; 2,000 (about 25 hours of annotation) reach **81.3**. Upweighting is level at best (81.5 at 2,000) and often worse.
- Two stages: **40 gold labels** (about 30 minutes) reach **83.2**, closing **85%** of the gap; 20 close 70% but runs are far apart; 8 is a lottery.
- Picking where to annotate (800 papers, second stage): random 83.6, where the teacher is unsure 84.5, where two teachers disagree **84.6**, above all-gold 84.0.
- The silver student copies 65% of the teacher's 418 test mistakes; the two-stage student drops to 32%, the same as a student that never saw the teacher.
- Gold alone needs about 1,000 labels just to match the silver student. The second stage takes 6 seconds with 8 labels, 10 minutes with 800.

**Caveats.** One easy task where words give the label away, one confident teacher, perfect simulated annotator, untuned second-stage recipe.

**Why it matters.** Distill first, then spend a small human labeling budget in a separate fine-tuning stage, not mixed into the silver set. Keep a random gold test set; it is the biggest labeling bill.

## 2. Self-Train, Then Buy: Budgeted Adaptation of Hate-Speech Classifiers under Cross-Dataset Shift

**Gal Shubeli, Dan Vilenchik, Tal Golan (Ben-Gurion University of the Negev)** · arXiv, 27 Nov 2026 · [arXiv:2611.37244](https://arxiv.org/abs/2611.37244)

**What they did.** Six cross-dataset transfers among Davidson, HatEval and HateXplain. A BERT classifier trained on the source dataset is adapted to the target with pseudo-labels from Meta-Llama-3-8B-Instruct (ten binary prompt variants), human labels, or both. Hybrid arms first adapt on pseudo-labels, then add batches of human-labeled target examples chosen at random, by BERT or Llama uncertainty, or by BERT-Llama disagreement.

**Key results.**
- Source-only BERT: mean target ROC AUC **0.672**. BERT-only self-training lowers it to 0.647.
- Llama's direct predictions: 0.874. Fine-tuning BERT on Llama's high-confidence pseudo-labels: **0.861**.
- Best hybrid arm per transfer: **0.914** mean target AUC at 2,000 human labels.
- A hybrid arm first beats the strongest zero-human-label policy after **200-800** labels.
- Under strong LLM supervision, combining LLM and human labels matters more than the acquisition strategy, especially at small budgets.

**Caveats.** English hate speech only; one main teacher (repeated with two open teachers for the main arms).

**Why it matters.** For a classifier facing a new domain, distill from an LLM first, then buy human labels; don't over-engineer which ones to buy at small budgets.

## 3. NeuroBlu Medication Insights Model: Expert-Reviewed LLM Pre-Annotation and Quantization for Efficient Medication Extraction from Clinical Notes

**Deepali Kulkarni, Amey Girdhari, Padmagirisan Sai Subramanian (KKT Technologies); Mayowa Oyesanya, Leslie Way, Sarah Davison (Holmusk Technologies)** · arXiv, 1 Dec 2026 · [arXiv:2612.01198](https://arxiv.org/abs/2612.01198)

**What they did.** MedGemma-27B fine-tuned with one recipe to return an eight-field JSON medication schema from de-identified psychiatric notes. Training sets: Gold (522 manually annotated notes), Hybrid (522 notes, few-shot LLM pre-annotation with expert review) and Gold+Hybrid (2,571 notes). Entity-level F1 with paired bootstrap intervals on a 256-note Gold test set; BF16, FP8 and NVFP4 versions of Gold+Hybrid compared on 1,133 notes with a 3-point non-inferiority margin.

**Key results.**
- Hybrid-only matched Gold-only on drug F1 (**0.875 vs 0.869**) and was better on changed drug status (**0.752 vs 0.569**) and change reasons (**0.705 vs 0.482**), with no field worse.
- Annotating 2,926 Hybrid notes took as long as 778 Gold notes: **3.8x** the throughput.
- Gold+Hybrid reached drug F1 **0.912** and beat Gold-only on seven of eight fields, but not Hybrid-only on the two change fields.
- FP8 and NVFP4 cut model size from **50.31 GB to 27.03 and 16.62 GB** and raised throughput **1.5x and 2.1x**. FP8 was non-inferior on **seven of eight** fields; NVFP4 on **four**, with its largest loss on change reasons (-4.3 F1).

**Caveats.** Small Gold test set (256 notes), as the authors note. The model is 27B, not small; the lessons are about labeling and serving cost.

**Why it matters.** Expert review of model drafts is a cheaper way to get training labels, and can be better on context-dependent fields. Test quantization field by field: the hardest fields break first.

## 4. Detecting Churn Intent in Customer Chatbots: Typed Decision Models Compared with Language Models and Trained Classifiers

**Christoph Weisser (Hochschule Bielefeld), Fabian Lukassen (University of Göttingen, Hochschule Bielefeld)** · arXiv, 26 Nov 2026 · [arXiv:2611.35810](https://arxiv.org/abs/2611.35810)

**What they did.** 16 typed decision models from vendors on OpenRouter, seven prompted LLMs and two trained classifiers (TF-IDF and sentence embeddings with logistic regression) on 317 English chatbot messages from a public churn corpus, including 81 "brand-dependent" messages that signal churn for one provider but not another. Measured F1, AUROC, calibration (ECE), the share decidable automatically at 95% accuracy, latency and cost, plus mixed-effects regression on every decision.

**Key results.**
- Six leading decision models (Decider V1.3, d1.2-ultra, Drex Max, Microsoft-Decision-1.1, Jev 1.14, HeyGen Decision 1): F1 **0.93-0.95**, AUROC 0.99, ECE 0.02-0.07. Best LLM, GPT-6.2 Sol: F1 0.94, ECE 0.03.
- The leaders can decide **96-100%** of messages automatically at 95% accuracy, with median latency **0.26-0.60 s**, at no more than **one fourteenth** of the best LLM's cost.
- The three smallest open decision models (Kev-4B, Clef Flash, Elephant-1) reach only **0.73-0.81** F1. As a class, decision models are not better calibrated than LLMs (median ECE 0.05 vs 0.06).
- Trained classifiers: F1 0.62 and 0.65, close to guessing on brand-dependent messages.
- Decision tuning helped the two small open models over their Qwen3.5-9B base on ordinary messages, but on brand-dependent messages all five open decision models were less likely to be right than their base models (raw: Mammoth-1 77% vs Qwen3.5-27B 96%).

**Caveats.** One English corpus, 317 messages; wide intervals on the automation measure.

**Why it matters.** Good decision models can automate a narrow yes/no task cheaply, but vendors vary widely, and fine-tuning for decisions can cost the context-dependent cases.

## 5. Confident, Not Calibrated: Auditing System-One Decision Models and LLMs for Automated Triage

**Nikhilesh Narkhede (independent researcher)** · arXiv, 30 Nov 2026 · [arXiv:2612.00235](https://arxiv.org/abs/2612.00235)

**What he did.** An audit of the open Laya decision model on CLINC150, Banking77 and MASSIVE (11 languages, 35 configurations), compared on the same items with Qwen3-8B. Calibration, stability under option reordering and growing option sets, behavior in low-resource languages, and a Laya-to-LLM cascade.

**Key results.**
- Laya's probabilities are miscalibrated in no consistent direction (too low on CLINC150, too high on most Banking77 and MASSIVE configurations), and its shipped temperatures make both worse.
- Only **28%** of items keep their answer across 11 orderings of the options; accuracy falls from **79% to 46%** between 20 and 40 options.
- On Khmer: **17%** accuracy at **69%** confidence.
- Qwen3-8B is 6 to 34 points more accurate and consistently over-confident; its stated confidence ranks answers worse than Laya's on four of five datasets.
- A Laya-to-LLM cascade saves **11-49%** of LLM compute at equal or better accuracy, but only where Laya is competent.

**Caveats.** One decision model, intent benchmarks only; single author.

**Why it matters.** Recalibrate per deployment, gate automation on risk-controlled thresholds, and judge confidence by ranking and certified coverage, not calibration error alone.

## Also noted

- **Fine-Tuning Without Gradients? Closed-Form, LLM-Written Classifiers on a Frozen Encoder** (Md Nasir Uddin and colleagues; Bangladesh University of Engineering and Technology; arXiv, 25 Nov 2026): an LLM writes programs that fit closed-form heads on a frozen RoBERTa-large; ahead of full fine-tuning and LoRA by 0.3-0.6 points at 512-8,192 labels on 11 development datasets, and 3.8-5.3 points with 16 labels per class; on six held-out datasets it stays ahead of LoRA and within half a point of full fine-tuning. [arXiv:2611.33972](https://arxiv.org/abs/2611.33972)
- **From Enterprise Pipelines to Agent Context: Distilling Compact Models for Schema Lineage** (Yi-Wei Chen, Jiaqi Yin, Meng-Lung Lee, Xiya Liu; Microsoft and independent researchers; arXiv, 1 Dec 2026): GPT-4.1 traces filtered by score, then SFT and GRPO on Qwen2.5-Coder-7B; reaches GPT-4o-level lineage score (0.5843 vs 0.5764), and feeding its lineage to a text-to-SQL agent lifts execution accuracy on lineage-dependent questions from 27.4% to 75.0%. [arXiv:2612.00941](https://arxiv.org/abs/2612.00941)
- **Understanding the Impact of Label Space Design in Named Entity Recognition** (Rafael Oleques Nunes, Dennis Giovani Balreira, Joel Luís Carbonera; arXiv, 1 Dec 2026): splitting boundary detection from typing, as a pipeline or a multi-task single encoder, improves macro-F1 by about six points over joint tagging on 11 Portuguese corpora, with a complementary check on 11 English ones. [arXiv:2612.02263](https://arxiv.org/abs/2612.02263)
- **Agreement With Humans Is Not a Property of the Judge** (Diya Narayanan; arXiv, 29 Nov 2026): on SummEval's 1,600 summaries, one LLM judge correlates 0.43-0.61 with the three experts and only 0.03-0.07 with the five crowdworkers; report which panel an agreement figure was computed against. [arXiv:2611.39969](https://arxiv.org/abs/2611.39969)

## Patterns this week

**Model labels teach, human labels correct.** A teacher's labels get a student most of the way (Riquet, Ben-Gurion); a few dozen to a few hundred human labels, used in a second stage, close the gap. **Make human labels cheaper.** Expert review of model drafts matched manual annotation and did better on context-dependent fields (Holmusk). **Check confidence on your own data.** The best decision models automate a narrow task well (Bielefeld), but probabilities can be confidently wrong under reordering, more options or a new language (Laya audit), and fine-tuning for decisions can hurt the context-dependent cases.
