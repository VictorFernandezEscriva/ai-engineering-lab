# Machine Learning

Machine learning is a field of artificial intelligence in which models learn patterns from data instead of relying only on manually programmed rules.

In supervised learning, the model receives input features together with known target values and learns a relationship that can later be used to make predictions on unseen data.

This section focuses on the fundamental workflow:

```text
data
  ↓
features + target
  ↓
training
  ↓
learned model
  ↓
inference
  ↓
evaluation
  ↓
generalization
```

The experiments are deliberately small and synthetic so that the learning process, model behavior and limitations remain easy to inspect.

Deep learning is a subfield of machine learning based on neural networks and is covered separately in the next topic.

## Topic Map

```text
ML → supervised learning → features / labels → classification → evaluation
   ├── ✅ Studied: decision trees, train/test splits, capacity and generalization
   └── ⬜ Future: regression, unsupervised learning, feature engineering,
                 validation / cross-validation and broader classical models
```

The completed foundation experiments are a scoped study, not completion of ML. scikit-learn is the implementation tool; model behavior and evaluation are the concepts. Neural-network methods continue in [Deep Learning](../02_deep_learning/README.md). See the [field map](../../docs/ai-engineering-map.md#machine-learning) and [learning route](../../ROADMAP.md).

## Available material

* [Experiment 01 — Decision Tree Failure Classification](01_decision_tree/README.md)
* [Experiment 02 — Overfitting and Generalization](02_overfitting/README.md)

## Concepts covered

The current experiments cover:

* supervised learning,
* features and targets,
* training and inference,
* decision trees,
* Gini impurity,
* train/test splits,
* reproducibility with random seeds,
* model evaluation,
* accuracy,
* generalization,
* generalization gap,
* overfitting,
* underfitting,
* model capacity,
* hyperparameters such as `max_depth`,
* label noise,
* the difference between training and test performance.

## What the experiments demonstrate

The decision-tree experiment shows how a supervised model can learn explicit decision rules from labelled data and use those rules during inference.

The overfitting experiment shows why training performance alone is not enough to evaluate a model. By comparing a depth-limited tree with an unrestricted tree, it demonstrates how additional model capacity can improve training accuracy while reducing performance on unseen data.

## Planned Applied ML Extensions (Supplementary)

**Phase 01 core experiments remain COMPLETE.** The following extensions are planned supplementary learning, outside the main ordered route. They neither reopen this phase nor replace the current target, Phase 05 — Local Model Inference. No new experiment is implemented and nothing here changes personal mastery.

The Cockpit groups these as cross-cutting concepts linked back to this ML topic, using the existing track and node schema. They are not prerequisites added to the completed core or the current target.

| Learning block | Planned concepts and bounded practical question |
|---|---|
| Problem, data and baselines | Classification, regression and predictive modeling; feature engineering; missing values, outliers, categorical variables, normalization/scaling, schema validation and data quality. Which simple baseline is adequate for the data and problem? |
| Validation, tuning and model understanding | Train / validation / test strategy, cross-validation, data leakage, imbalanced datasets, metric selection, manual search, grid/random search, hyperparameter optimization and model comparison. Inspect feature importance, permutation importance, local/global explanations and interpretability without treating explanations as causal evidence. |
| Ensembles and tabular modeling | Bagging, boosting, bias/variance trade-off, hyperparameters, feature importance and tabular-data performance. Compare a Random Forest and one boosting implementation with a simpler baseline; mastering every library is unnecessary. |
| Forecasting and time series | Time ordering, lag features, rolling features, time-series train/test splits, walk-forward validation, forecasting metrics and baseline forecasting. Compare naive/seasonal baselines, scikit-learn with engineered lag features, tree boosting and optionally statsmodels; prevent future information from leaking into features or tuning. |
| Anomaly detection and rare events | Supervised vs unsupervised anomaly detection, distance/statistical concepts, Isolation Forest with scikit-learn and precision/recall trade-offs for rare events. Autoencoder concepts come later. |

Technology priorities: **Random Forest** and **XGBoost** (or one equivalent boosting implementation) are planned hands-on extensions. **LightGBM, CatBoost, Optuna, SHAP and statsmodels** are comparison options; Optuna comes after manual/grid/random search and cross-validation, SHAP after basic feature/permutation importance. None is a prerequisite for basic ML or a package to install now.

The engineering decision is: **business problem → data characteristics → baseline → candidate approaches → evaluation metric → validation → compare → choose the simplest adequate solution**. Candidates include a linear/logistic model, tree, Random Forest, gradient boosting, neural network, LLM, RAG or agent. Generative AI is not the default solution.

See [professional capabilities](../../docs/professional-capabilities.md#applied-ml-and-model-selection) for the capability mapping and [the roadmap supplement](../../ROADMAP.md#planned-applied-ml-extensions-supplementary) for placement. ZERO EXTRA COST: use local execution and free resources; implementations and additional dependencies wait until an experiment is reached.

## Intentionally not covered yet

This section does not yet study:

* cross-validation,
* repeated train/test evaluation,
* systematic hyperparameter tuning,
* validation sets,
* precision, recall and F1 in depth,
* ROC/AUC,
* calibrated probabilities,
* class imbalance in depth,
* feature engineering,
* production model monitoring,
* real-world deployment.

These topics will be introduced when they become relevant in later experiments.

See the [roadmap](../../ROADMAP.md).

## Status

The current machine-learning experiments have been reviewed, executed and documented.

Observed results and limitations are recorded inside each experiment.

This section represents verified learning progress and practical experimentation, not a claim of mastery of the machine-learning field.
