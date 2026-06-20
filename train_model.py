# ==========================================
# StockPredict AI
# train_model.py
# ==========================================

import os
import pickle
import numpy as np # type: ignore
import pandas as pd # type: ignore
import yfinance as yf # type: ignore

from sklearn.preprocessing import MinMaxScaler # type: ignore

from tensorflow.keras.models import Sequential # type: ignore
from tensorflow.keras.layers import ( # type: ignore
    LSTM,
    Dense,
    Dropout
)

# ==========================================
# CREATE MODELS FOLDER
# ==========================================

os.makedirs("models", exist_ok=True)

# ==========================================
# DOWNLOAD STOCK DATA
# ==========================================

print("Downloading stock data...")

df = yf.download(
    "RELIANCE.NS",
    start="2018-01-01",
    end="2025-01-01"
)

if df.empty:
    raise Exception("Failed to download stock data.")

# ==========================================
# USE CLOSE PRICE
# ==========================================

data = df[['Close']]

# ==========================================
# SCALE DATA
# ==========================================

scaler = MinMaxScaler(feature_range=(0, 1))

scaled_data = scaler.fit_transform(data)

# Save scaler
with open("models/scaler.pkl", "wb") as file:
    pickle.dump(scaler, file)

# ==========================================
# CREATE TRAINING DATA
# ==========================================

X_train = []
y_train = []

for i in range(60, len(scaled_data)):
    X_train.append(scaled_data[i-60:i, 0])
    y_train.append(scaled_data[i, 0])

X_train = np.array(X_train)
y_train = np.array(y_train)

# Reshape for LSTM

X_train = np.reshape(
    X_train,
    (X_train.shape[0], X_train.shape[1], 1)
)

print("Training samples:", len(X_train))

# ==========================================
# BUILD MODEL
# ==========================================

model = Sequential()

model.add(
    LSTM(
        units=64,
        return_sequences=True,
        input_shape=(60, 1)
    )
)

model.add(Dropout(0.2))

model.add(
    LSTM(
        units=64,
        return_sequences=False
    )
)

model.add(Dropout(0.2))

model.add(Dense(25))
model.add(Dense(1))

# ==========================================
# COMPILE MODEL
# ==========================================

model.compile(
    optimizer="adam",
    loss="mean_squared_error"
)

# ==========================================
# TRAIN MODEL
# ==========================================

print("Training model...")

model.fit(
    X_train,
    y_train,
    batch_size=32,
    epochs=10,
    verbose=1
)

# ==========================================
# SAVE MODEL
# ==========================================

model.save("models/lstm_model.h5")

print("\nModel saved successfully!")
print("Location: models/lstm_model.h5")

# ==========================================
# DONE
# ==========================================

print("\nTraining Completed Successfully.")