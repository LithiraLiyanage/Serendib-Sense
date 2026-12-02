# Related Literature — Serendib Sense

This is a focused background review, not a systematic literature review. It connects published research to the design decisions in this project.

## Classical sentiment classification

Pang, Lee and Vaithyanathan (2002) investigated supervised machine learning for review sentiment classification. Their comparison of conventional text classifiers provides a historical motivation for establishing lexical baselines before using neural models.

Application: Serendib Sense evaluates a majority baseline, Naive Bayes, Logistic Regression and calibrated linear SVM before testing additional lexical features. These are domain-specific experiments, not a reproduction of the original movie-review study.

Reference: Pang, B., Lee, L., & Vaithyanathan, S. (2002). *Thumbs up? Sentiment Classification using Machine Learning Techniques*. EMNLP, 79–86. https://aclanthology.org/W02-1011/

## Efficient contextual language models

Sanh et al. (2019) developed DistilBERT using knowledge distillation during pretraining to obtain a smaller BERT-derived language model that can be adapted to downstream tasks. The paper motivates investigating whether compact contextual models offer an acceptable quality/computation trade-off.

Application: Serendib Sense fine-tunes the published DistilBERT checkpoint rather than performing knowledge distillation from scratch. It compares the resulting classifier to TF-IDF baselines and measures CPU inference latency on the project's own workload. The original paper's benchmarks should not be interpreted as guarantees of local performance.

Reference: Sanh, V., Debut, L., Chaumond, J., & Wolf, T. (2019). *DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter*. arXiv:1910.01108. https://arxiv.org/abs/1910.01108

## Tourism reviews and weak supervision

The original Sri Lankan tourism dataset and the subsequent sentiment-enriched release provide a relevant domain corpus. The latter distinguishes rating categories from textual sentiment predictions; these need not coincide. A three-star rating, for example, is not definitive evidence of neutral written sentiment.

Application: the project deliberately trains against rating categories instead of the upstream automated sentiment predictions. This avoids treating another classifier's output as the target, but it does not establish human-labeled truth. A separate independently annotated evaluation would be necessary to assess actual textual sentiment.

References:

- Sewwandi, T. (2023). *Tourism and Travel Reviews: Sri Lankan Destinations* (v1). Mendeley Data. https://doi.org/10.17632/2nbvx5m4hs.1
- Abaiyan et al. (2026). *Sri Lankan Tourism Review Sentiment-Rating Incongruence Dataset* (v1.0.0). Hugging Face. https://doi.org/10.57967/hf/9407

## Research synthesis

The project addresses a practical question at the intersection of domain NLP and research engineering: comparing lexical and compact contextual classifiers using a shared evaluation protocol, while reporting model quality, interpretability and inference costs. It does not propose a novel architecture or claim state-of-the-art sentiment recognition. Future work should establish stronger ground truth, investigate class imbalance, document domain transfer and extend evaluation beyond the current review-level random split.
