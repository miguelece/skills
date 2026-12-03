# Examples: leakage in model evaluation

One section per check, in the order `module.yaml` declares them. Each holds a
bad example that shows the defect the check states and a good example, the
nearest correct version, that does not trigger it. The code is invented for
the purpose and trimmed to the lines the check reads. Imports are left out.
`X` and `y` are NumPy arrays of features and labels, one row per example, in no
special order unless the text says so.

## ml-evaluation-leakage/trained-on-scored-rows

**Bad.** The slices overlap, so the model has trained on 200 of the 400 rows
that score it:

```python
order = np.random.default_rng(0).permutation(1000)
train, test = order[:800], order[600:]

model = LogisticRegression().fit(X[train], y[train])
print("test accuracy", model.score(X[test], y[test]))
```

**Good.** The test rows start where the training rows end:

```python
order = np.random.default_rng(0).permutation(1000)
train, test = order[:800], order[800:]

model = LogisticRegression().fit(X[train], y[train])
print("test accuracy", model.score(X[test], y[test]))
```

## ml-evaluation-leakage/copies-made-before-split

**Bad.** Each image gets a mirrored copy, and the shuffle can then put the image
in the training data and its copy in the test data:

```python
images = np.concatenate([images, images[:, :, ::-1]])
labels = np.concatenate([labels, labels])

order = np.random.default_rng(0).permutation(len(images))
cut = int(0.8 * len(images))
train, test = order[:cut], order[cut:]

model.fit(images[train], labels[train])
print("test accuracy", accuracy(model, images[test], labels[test]))
```

**Good.** Only the training images are copied, after the split:

```python
order = np.random.default_rng(0).permutation(len(images))
cut = int(0.8 * len(images))
train, test = order[:cut], order[cut:]

train_images = np.concatenate([images[train], images[train][:, :, ::-1]])
train_labels = np.concatenate([labels[train], labels[train]])

model.fit(train_images, train_labels)
print("test accuracy", accuracy(model, images[test], labels[test]))
```

## ml-evaluation-leakage/sources-divided-by-split

**Bad.** Each patient has many scans, and the shuffle puts some of a patient's
scans on each side:

```python
"""Detects the disease in patients the clinic has not seen before."""
scans = pd.read_csv("scans.csv")  # patient_id, age, density, ill
scans = scans.sample(frac=1, random_state=0)
cut = int(0.8 * len(scans))
train, test = scans[:cut], scans[cut:]

model = RandomForestClassifier().fit(train[FEATURES], train["ill"])
print("test accuracy", model.score(test[FEATURES], test["ill"]))
```

**Good.** The patients are divided, and each one's scans stay together:

```python
"""Detects the disease in patients the clinic has not seen before."""
scans = pd.read_csv("scans.csv")  # patient_id, age, density, ill
patients = np.random.default_rng(0).permutation(scans["patient_id"].unique())
test_patients = patients[: len(patients) // 5]
in_test = scans["patient_id"].isin(test_patients)
train, test = scans[~in_test], scans[in_test]

model = RandomForestClassifier().fit(train[FEATURES], train["ill"])
print("test accuracy", model.score(test[FEATURES], test["ill"]))
```

## ml-evaluation-leakage/trained-on-later-rows

**Bad.** The model predicts the next day's demand, and the shuffle trains it on
days that come after the ones it is tested on:

```python
days = pd.read_csv("demand.csv").sort_values("date")
days["next_demand"] = days["demand"].shift(-1)
days = days.dropna()

train, test = train_test_split(days, test_size=0.2, random_state=0)
model = Ridge().fit(train[FEATURES], train["next_demand"])
print("test score", model.score(test[FEATURES], test["next_demand"]))
```

**Good.** The model trains on the earlier days and is tested on the later ones:

```python
days = pd.read_csv("demand.csv").sort_values("date")
days["next_demand"] = days["demand"].shift(-1)
days = days.dropna()

cut = int(0.8 * len(days))
train, test = days[:cut], days[cut:]
model = Ridge().fit(train[FEATURES], train["next_demand"])
print("test score", model.score(test[FEATURES], test["next_demand"]))
```

## ml-evaluation-leakage/labels-used-before-split

**Bad.** The 25 columns are chosen by how well they match every label, those of
the test rows included:

```python
match = np.abs([np.corrcoef(column, y)[0, 1] for column in X.T])
X = X[:, np.argsort(match)[-25:]]

X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)
model = LogisticRegression().fit(X_train, y_train)
print("test accuracy", model.score(X_test, y_test))
```

**Good.** The columns are chosen from the training rows alone:

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)
match = np.abs([np.corrcoef(column, y_train)[0, 1] for column in X_train.T])
best = np.argsort(match)[-25:]

model = LogisticRegression().fit(X_train[:, best], y_train)
print("test accuracy", model.score(X_test[:, best], y_test))
```

## ml-evaluation-leakage/preprocessing-fitted-before-split

**Bad.** The mean and the deviation come from all the rows, so the test rows
help to scale the training data:

```python
X = (X - X.mean(axis=0)) / X.std(axis=0)

X_train, y_train = X[:800], y[:800]
X_test, y_test = X[800:], y[800:]
model = LogisticRegression().fit(X_train, y_train)
print("test accuracy", model.score(X_test, y_test))
```

**Good.** They come from the training rows, and both parts are scaled by them:

```python
X_train, y_train = X[:800], y[:800]
X_test, y_test = X[800:], y[800:]
mean, deviation = X_train.mean(axis=0), X_train.std(axis=0)

model = LogisticRegression().fit((X_train - mean) / deviation, y_train)
print("test accuracy", model.score((X_test - mean) / deviation, y_test))
```

## ml-evaluation-leakage/chosen-by-reported-score

**Bad.** The depth is picked by the test score, and that same score is printed
as the result:

```python
X_train, y_train = X[:800], y[:800]
X_test, y_test = X[800:], y[800:]

scores = {}
for depth in (2, 4, 8, 16):
    model = DecisionTreeClassifier(max_depth=depth).fit(X_train, y_train)
    scores[depth] = model.score(X_test, y_test)
best = max(scores, key=scores.get)
print("best depth", best, "accuracy", scores[best])
```

**Good.** The depth is picked on other rows, and the test rows are used once:

```python
X_train, y_train = X[:600], y[:600]
X_valid, y_valid = X[600:800], y[600:800]
X_test, y_test = X[800:], y[800:]

scores = {}
for depth in (2, 4, 8, 16):
    model = DecisionTreeClassifier(max_depth=depth).fit(X_train, y_train)
    scores[depth] = model.score(X_valid, y_valid)
best = max(scores, key=scores.get)
model = DecisionTreeClassifier(max_depth=best).fit(X_train, y_train)
print("best depth", best, "accuracy", model.score(X_test, y_test))
```

## ml-evaluation-leakage/stopped-by-reported-score

**Bad.** The result is the best test accuracy of any epoch:

```python
train_set, test_set = Subset(data, range(800)), Subset(data, range(800, 1000))

best = 0.0
for epoch in range(50):
    train_one_epoch(model, train_set)
    best = max(best, accuracy(model, test_set))
print("test accuracy", best)
```

**Good.** Other rows pick the epoch, and the model kept is tested once:

```python
train_set, valid_set = Subset(data, range(600)), Subset(data, range(600, 800))
test_set = Subset(data, range(800, 1000))

best = 0.0
for epoch in range(50):
    train_one_epoch(model, train_set)
    score = accuracy(model, valid_set)
    if score > best:
        best = score
        torch.save(model.state_dict(), "best.pt")
model.load_state_dict(torch.load("best.pt"))
print("test accuracy", accuracy(model, test_set))
```
