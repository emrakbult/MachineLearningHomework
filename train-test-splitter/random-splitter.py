import random

import pandas as pd
from sklearn.datasets import load_iris
from IPython.display import display

def random_splitter(x, y, train_percentage, random_state=32):
    if len(x) != len(y):
        raise ValueError("x ve y aynı sayıda örnek içermeli.")
    if not 0 <= train_percentage <= 100:
        raise ValueError("train_percentage 0 ile 100 arasında olmalı.")

    rng = random.Random(random_state)
    train_size = int(len(x) * (train_percentage / 100))
    train_indices = []
    test_indices = []

    for index in range(len(x)):
        remaining_samples = len(x) - index
        remaining_train = train_size - len(train_indices)

        # Kalan eğitim kontenjanına göre her örneği yalnızca bir kez seç.
        if rng.random() < remaining_train / remaining_samples:
            train_indices.append(index)
        else:
            test_indices.append(index)

    x_train = x[train_indices]
    x_test = x[test_indices]
    y_train = y[train_indices]
    y_test = y[test_indices]

    return x_train, x_test, y_train, y_test

iris = load_iris()
x = iris.data
feature_names = iris.feature_names
y = iris.target
df = pd.DataFrame(x, columns=feature_names)
df["target"] = y

x_train, x_test, y_train, y_test = random_splitter(x, y, 70)

x_train_df = pd.DataFrame(x_train, columns=iris.feature_names)
x_test_df = pd.DataFrame(x_test, columns=iris.feature_names)

y_train_df = pd.DataFrame(y_train, columns=["target"])
y_test_df = pd.DataFrame(y_test, columns=["target"])
display(x_train_df.tail())
display(y_train_df.tail())
display(x_test_df.tail())
display(y_test_df.tail())
