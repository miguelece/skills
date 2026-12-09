---
sources:
  - id: leakage-in-notebooks
    title: "Yang et al.: Data Leakage in Notebooks: Static Detection and Better Processes"
    url: https://arxiv.org/abs/2209.03345
    date: 2022-09-07
  - id: reproducibility-crisis
    title: "Kapoor and Narayanan: Leakage and the Reproducibility Crisis in ML-based Science"
    url: https://arxiv.org/abs/2207.07048
    date: 2022-07-14
  - id: ml-pitfalls
    title: "Lones: How to avoid machine learning pitfalls, version 5"
    url: https://arxiv.org/abs/2108.02497
    date: 2024-08-29
  - id: which-leakage-matters
    title: "Roth: Which Leakage Types Matter?, version 2"
    url: https://arxiv.org/abs/2604.04199
    date: 2026-05-29
  - id: recommender-reproducibility
    title: "Ferrari Dacrema et al.: A Troubling Analysis of Reproducibility and Progress in Recommender Systems Research, version 3"
    url: https://arxiv.org/abs/1911.07698
    date: 2021-01-07
  - id: sklearn-pitfalls
    title: "scikit-learn 1.9.1 documentation: Common pitfalls and recommended practices"
    url: https://scikit-learn.org/stable/common_pitfalls.html
    date: 2026-12-03
  - id: sklearn-cross-validation
    title: "scikit-learn 1.9.1 documentation: Cross-validation"
    url: https://scikit-learn.org/stable/modules/cross_validation.html
    date: 2026-12-03
  - id: sklearn-grid-search
    title: "scikit-learn 1.9.1 documentation: Tuning the hyper-parameters of an estimator"
    url: https://scikit-learn.org/stable/modules/grid_search.html
    date: 2026-12-03
  - id: sklearn-nested
    title: "scikit-learn 1.9.1 documentation: Nested versus non-nested cross-validation"
    url: https://scikit-learn.org/stable/auto_examples/model_selection/plot_nested_cross_validation_iris.html
    date: 2026-12-03
  - id: sklearn-target-encoder
    title: "scikit-learn 1.9.1 documentation: TargetEncoder"
    url: https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.TargetEncoder.html
    date: 2026-12-03
  - id: pytorch-data
    title: "PyTorch 2.15 documentation: torch.utils.data"
    url: https://docs.pytorch.org/docs/2.15/data.html
    date: 2026-12-03
  - id: imbalanced-learn-pitfalls
    title: "imbalanced-learn 0.14.2 documentation: Common pitfalls and recommended practices"
    url: https://imbalanced-learn.org/stable/common_pitfalls.html
    date: 2026-12-03
  - id: lightning-evaluation
    title: "PyTorch Lightning 2.6.6 documentation: Validate and test a model"
    url: https://lightning.ai/docs/pytorch/stable/common/evaluation_intermediate.html
    date: 2026-12-03
findings:
  - id: scored-rows-must-be-unseen
    claim: >-
      A model that only repeats the labels it has seen scores perfectly on its
      training rows and predicts nothing useful on new ones. The notebook study
      calls test rows used in training or tuning overlap leakage.
    confidence: strong
    sources: [leakage-in-notebooks, sklearn-cross-validation, reproducibility-crisis]
  - id: random-splits-differ-by-default
    claim: >-
      A random split comes out differently each time it is drawn unless its
      seed or generator is fixed. scikit-learn fixes none by default, and
      PyTorch's `random_split` documents a fixed generator for repeatable
      results.
    confidence: strong
    sources: [sklearn-pitfalls, pytorch-data]
  - id: copies-cross-a-later-split
    claim: >-
      When rows are oversampled or augmented before the split, what is made from
      one row can land in both the training and the test data. Experiments on
      tabular data measured a clear rise in the score.
    confidence: strong
    sources:
      - leakage-in-notebooks
      - reproducibility-crisis
      - ml-pitfalls
      - which-leakage-matters
      - imbalanced-learn-pitfalls
  - id: rows-of-one-source-are-dependent
    claim: >-
      Rows from one person or unit depend on each other, so a test of how a
      model does on new ones must keep each source on one side of the split. It
      is not leakage when the claim is about data with the same dependence.
    confidence: strong
    sources: [sklearn-cross-validation, reproducibility-crisis, ml-pitfalls]
  - id: later-rows-reveal-the-future
    claim: >-
      When a model predicts a future outcome, training rows dated after the test
      rows give it information it would not have. Ordinary cross-validation does
      this to time series, and folds that train only on earlier rows avoid it.
    confidence: strong
    sources: [reproducibility-crisis, ml-pitfalls, sklearn-cross-validation]
  - id: label-based-steps-leak-labels
    claim: >-
      Choosing features by their labels on all the rows uses the test rows'
      labels. scikit-learn's example reaches an accuracy of 0.76 on random data
      this way, and 0.5 when only the training rows are used. Replacing a
      category with its average label can leak labels too.
    confidence: strong
    sources: [sklearn-pitfalls, reproducibility-crisis, sklearn-target-encoder]
  - id: preprocessing-learns-from-training-rows
    claim: >-
      Scaling, imputation, PCA and text vectorizing must be learned from the
      training rows and then applied to the test rows. The notebook study calls
      the opposite preprocessing leakage, and finds that a step which treats
      each row by itself does not cause it.
    confidence: strong
    sources: [leakage-in-notebooks, sklearn-pitfalls, ml-pitfalls]
  - id: scaling-leaks-are-often-small
    claim: >-
      Learning a scaler from all the rows usually changes the score very little.
      The notebook study says so of similar training and test data, and
      experiments on 2,047 tabular datasets found almost no effect.
    confidence: strong
    sources: [leakage-in-notebooks, which-leakage-matters]
  - id: choosing-by-a-score-inflates-it
    claim: >-
      Rows used again and again to choose between models or settings are no
      longer unseen, and the best score on them is too high. The notebook study
      calls it multi-test leakage. The remedy is a last score on rows kept out
      of the choice. Reporting the best of several random seeds inflates the
      score too.
    confidence: strong
    sources:
      - leakage-in-notebooks
      - ml-pitfalls
      - sklearn-grid-search
      - sklearn-nested
      - which-leakage-matters
  - id: stopping-on-test-rows-leaks
    claim: >-
      Picking the number of epochs by the test score leaks the test data into
      the result. A study of published recommender systems found it in their
      code, and experiments on tabular data found a small rise in the score.
      PyTorch Lightning's documentation tests only the model already chosen by
      its validation score.
    confidence: strong
    sources: [recommender-reproducibility, which-leakage-matters, lightning-evaluation]
---

# Leakage in model evaluation: findings behind the checks

Researched 2026-12-03. The three forms the checks start from are those of the
notebook study by Yang et al., which was read whole: overlap, multi-test and
preprocessing leakage. The other papers were read in the sections that bear on a
check. A paper's `date` is that of the version read, and a documentation page's
is the day it was read.

The study leaves out two more forms, because finding them takes an understanding
of the data: rows that depend on each other, and time series. The other papers
and scikit-learn cover both. Their two checks ask for what shows how the rows
are related and what the model is for.

Judgements the sources do not settle:

- **Severity follows the measured effect.** Scaling on all the rows is `low`,
  although most guides put it first. The only large measurement is one author's
  preprint, on tabular data. Images, text and sound may differ.
- **Listing several models' scores is not a defect.** The notebook study warns
  of any repeated test, and says some of those warnings are spurious. Here the
  code or a document must show that one was picked by that score.
- **A validation set counts as scored rows.** The study says so of overlap and
  preprocessing. For a choice, the set's name does not matter, only whether the
  reported score comes from it.
- **Overlapping windows split in time order are let through.** Only the few
  beside the cut share anything, and no source read measures them.
- **Numbering the class labels is let through.** It gives each class a number
  and learns nothing about the rows.

## The triggers

They name the libraries that train models: scikit-learn, PyTorch, TensorFlow,
Keras, XGBoost, LightGBM, CatBoost, and Optax for JAX. Each is looked for in
`pyproject.toml`, `requirements.txt`, `environment.yml` and `setup.py`. The
marker `torch` also matches conda's `pytorch` and `transformers[torch]`.

Each is also looked for as an import, in a `.py` file or a notebook's code
cell, by its import name: `sklearn`, `torch`, `tensorflow`, `keras`, `optax`,
`xgboost`, `lightgbm` and `catboost`. A project can train a model while its
dependency files declare nothing, its `pyproject.toml` holding only test
settings, say, and its training code still has to import the library.

Left out:

- **`jax` itself**, which also matches any name that holds `ajax`.
- **NumPy, pandas and SciPy**, which much code uses with no model.
- **Any notebook or `train.py`**, whose name alone does not show a model.

What the triggers still miss:

- **A library loaded without an import statement**, through `importlib` or
  `__import__` with a computed name, or code run from a string.
- **A library named only in a dependency file the triggers do not read**,
  such as `setup.cfg`, a `Pipfile`, `environment.yaml` or
  `requirements-dev.txt`, with no `.py` file or notebook importing it.
- **Training code in a file the import trigger does not read**, such as a
  `.pyx` file, an IPython `.ipy` script, which a notebook's `%run` can run,
  or a notebook in a format other than Jupyter's.
- **A library the triggers do not name**, such as `transformers` on its own
  or JAX without Optax, under either trigger.

## What this does not cover

- **Duplicates already in the data**, which reading the code cannot show.
- **A feature that gives the answer away**, or that is not known when the
  prediction is made. Finding one takes knowledge of the subject.
- **A preprocessing step fitted again on the test rows alone.** The test rows
  are then scaled unlike the training rows, which is a mistake, but the training
  data learns nothing from them.
- **A language model whose training data held the benchmark.**
- **Test data that does not resemble the data the model will meet.**
- **A design document.** The defects show in code.
