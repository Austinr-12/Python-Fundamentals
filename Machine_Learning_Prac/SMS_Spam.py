# %% imports/initial data read
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import tensorflow_hub as hub
from pathlib import Path



DATA_DIR = Path(__file__).parent
df = pd.read_csv(DATA_DIR / "spam.csv", encoding = "latin-1")
print(df.head())

# %% cleaning data
df = df.drop(['Unnamed: 2', 'Unnamed: 3', 'Unnamed: 4'], axis = 1)
df = df.rename(columns = {'v1': 'label', 'v2': 'Text'})
df['label_enc'] = df['label'].map({'ham' : 0, 'spam': 1})
print(df.head())
# %%
X_train, X_test, y_train, y_test = train_test_split(
    df['Text'],
    df['label_enc'],
    test_size = 0.2,
    random_state = 42
)

X_train_np = X_train.to_numpy()
X_test_np = X_test.to_numpy()
y_train_np = y_train.to_numpy()
y_test_np = y_test.to_numpy()
# %%

avg_words_len = round(sum([len(i.split()) for i in df['Text']]) / len(df['Text']))
total_words_length = len(set(" ".join(df['Text']).split()))

print(f"Data Loaded. Training samples: {len(X_train_np)}")
print(f"Average words per message: {avg_words_len}")
print(f"Approximate vocabulary size: {total_words_length}")
# %%

def compile_and_fit(model, epochs = 5):
    model.complie(
        optimizer = 'adam',
        loss = 'binary_corssentropy',
        metrics = ['accuracy']
    )
    history = model.fit(
        X_train_np,
        y_train_np,
        epochs = epochs,
        validation_data = (X_test_np, y_test_np)
    )
    return history