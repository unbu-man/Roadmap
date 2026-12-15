# Machine learning and AI

[Career map](../README.md) · [12-week plan](../plan.md) · [Resources](../resources.md)

Start by evaluating a simple model. Then choose between building applications, operating models and improving the models themselves. For the language projects, a small labeled test set is a useful first deliverable.

[Machine Learning Engineer](#machine-learning-engineer) · [MLOps Engineer](#mlops-engineer) · [AI Application Engineer](#ai-application-engineer) · [NLP Engineer](#nlp-engineer) · [Speech ML Engineer](#speech-ml-engineer) · [Computer Vision Engineer](#computer-vision-engineer) · [Search and Recommender Engineer](#search-and-recommender-engineer) · [ML Research Scientist](#ml-research-scientist)

## Machine Learning Engineer

**How do we put a model into an application?**

1. Train and evaluate a small baseline. Learn Python packages, type checks and unit tests.
2. Package preprocessing and prediction together. Define input and output schemas and test edge cases.
3. Serve through a batch command or API. Measure latency, memory and agreement with offline predictions.

**Portfolio project**

Build a weekly forecast job that accepts a sales file and writes predictions with model and data versions.

**Check your work**

Compare a fixed example with the training notebook. Handle a missing column and a new product explicitly.

**Go further**

Study scaling, efficient inference and monitoring.

## MLOps Engineer

**Can we reproduce and monitor a model release?**

1. Learn how a model moves from training to evaluation and release. Practice Git, tests and containers.
2. Track data versions, parameters, artifacts and metrics with MLflow or a simple manifest.
3. Automate release checks, monitor input changes and design rollback and delayed quality checks.

**Portfolio project**

Create a local release pipeline that compares a candidate forecast with the deployed baseline.

**Check your work**

Reproduce a run, block an intentionally worse candidate and restore the previous version. Distinguish input drift from measured performance loss.

**Go further**

Learn orchestration and model infrastructure.

## AI Application Engineer

**Can an assistant answer from trusted documents?**

1. Define questions the assistant can answer, sources it may use and cases it should decline.
2. Start with keyword retrieval. Add embeddings, chunking and retrieval-augmented generation (RAG) only after measuring retrieval.
3. Evaluate retrieval and grounded answers separately. Track unsupported claims, latency and cost.

**Portfolio project**

Build a Khmer and English FAQ assistant over public product manuals. Create a test set with paraphrases and unanswerable questions.

**Check your work**

Check whether the correct source appears in the first five results and whether each answer is supported by its citation. Report abstentions separately.

**Go further**

Study reranking, multilingual evaluation and tool use.

## NLP Engineer

**Can a model understand text in different languages?**

1. Learn Unicode, text normalization, segmentation and label guidelines. Inspect samples in each language.
2. Build a character n-gram TF-IDF classifier. Split by source or conversation to reduce near-duplicate leakage.
3. Compare a multilingual encoder, inspect the confusion matrix and report macro F1 and per-language results.

**Portfolio project**

Classify synthetic Khmer and English support messages by intent. Include mixed-language examples and an unknown category.

**Check your work**

Show three errors, one disputed label and the effect of normalization on Khmer text. Keep a copy of the original text.

**Go further**

Study multilingual embeddings, tokenizer efficiency and fine-tuning.

## Speech ML Engineer

**How well can we transcribe new speakers?**

1. Learn sampling rates, audio duration, segmentation, transcription conventions and permission to use recordings.
2. Run a pretrained speech recognizer. Reserve speakers for evaluation and document text normalization.
3. Measure character error rate and inspect subtitle timing. Evaluate noise and speaker groups separately.

**Portfolio project**

Create a short Khmer subtitle demo using recordings you have permission to use. Compare raw and corrected transcripts.

**Check your work**

Show substitutions, insertions and deletions. Explain how whitespace handling affects the score and inspect subtitle readability.

**Go further**

Study forced alignment and adaptation to a new domain.

## Computer Vision Engineer

**Can we identify a product from an image?**

1. Define image classes and labeling guidelines. Inspect class balance and duplicate photos.
2. Split by physical item or capture session. Train a simple baseline before transfer learning.
3. Use augmentation on training images and inspect mistakes by lighting, angle and background.

**Portfolio project**

Classify product packaging from a small set of permitted photos. Reserve a separate session for the final test.

**Check your work**

Report per-class recall and show failures on unfamiliar backgrounds. Check that no near-duplicate crosses the split.

**Go further**

Study detection, segmentation and on-device inference.

## Search and Recommender Engineer

**Which results belong at the top?**

1. Define relevance and label a small set of query–document pairs. For recommendations, define the user action and time boundary.
2. Build a keyword search or popularity baseline. Separate candidate generation from ranking.
3. Try semantic retrieval or collaborative filtering. Measure top-k relevance, coverage and response time.

**Portfolio project**

Build a bilingual document search demo. Compare keyword and embedding retrieval on the same held-out queries.

**Check your work**

Count how often a relevant document appears in the first five. Inspect no-result queries and explain how you would handle a new item.

**Go further**

Study ranking metrics, feedback bias and online experiments.

## ML Research Scientist

**Does a new method improve on a published baseline?**

1. Build a foundation in calculus, probability, linear algebra, optimization and deep learning.
2. Select a narrow paper. Identify its central claim, data split, baseline and compute requirements.
3. Reproduce a small experiment, vary one factor at a time and report variation across seeds.

**Portfolio project**

Compare two text representations on the same classification task with a fixed training budget.

**Check your work**

Publish the setup, negative results and limitations. Explain exactly which claim your experiment can test.

**Go further**

Develop a new hypothesis and seek peer feedback on the design.

[Back to the career map](../README.md) · [Plan your project](../plan.md#portfolio-checklist)
