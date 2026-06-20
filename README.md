# 📈 StockPredict AI

## Overview

StockPredict AI is an AI-powered stock market prediction web application developed using Flask, Python, TensorFlow, and LSTM (Long Short-Term Memory) neural networks. The system analyzes historical stock market data and predicts future stock prices using deep learning techniques.

The application provides an interactive dashboard, market analytics, prediction graphs, and real-time stock insights through a modern and responsive user interface.

---

## Features

### 🔐 User Authentication

* User Login
* User Registration
* Secure Logout System

### 📊 Stock Prediction

* AI-Based Stock Price Prediction
* LSTM Deep Learning Model
* Historical Data Analysis
* Future Price Forecasting

### 📈 Interactive Visualization

* Dynamic Stock Charts
* Real-Time Prediction Graphs
* Performance Analytics Dashboard
* Market Trend Visualization

### 📉 Market Insights

* NIFTY 50 Overview
* SENSEX Overview
* Market Performance Indicators
* Trending Stock Analysis

### 📱 Responsive Design

* Mobile Friendly
* Tablet Friendly
* Desktop Compatible
* Modern UI/UX Design

---

## Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript
* Chart.js

### Backend

* Python
* Flask

### Machine Learning

* TensorFlow
* Keras
* LSTM Neural Network
* Scikit-Learn

### Database

* MongoDB

### Data Source

* Yahoo Finance API (yFinance)

---

## Project Structure

```text
StockPredict-AI/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── lstm_model.h5
│   └── scaler.pkl
│
├── templates/
│   ├── home.html
│   ├── login.html
│   ├── signup.html
│   ├── dashboard.html
│   ├── prediction.html
│   ├── analytics.html
│   ├── features.html
│   ├── market.html
│   ├── about.html
│   └── logout.html
│
├── static/
│   ├── css/
│   ├── js/
│   ├── images/
│   └── videos/
│
└── database/
    └── mongodb
```

---

## Installation

### Step 1: Clone the Repository

```bash
git clone <repository-url>
```

### Step 2: Open Project Folder

```bash
cd StockPredict-AI
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Train the Model

```bash
python train_model.py
```

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Open Browser

```text
http://127.0.0.1:5000
```

---

## Working Process

1. User logs into the system.
2. User selects a stock company.
3. Historical stock data is collected.
4. Data is preprocessed and normalized.
5. LSTM model analyzes stock patterns.
6. Future stock prices are predicted.
7. Results are displayed with charts and analytics.

---

## Machine Learning Model

### LSTM (Long Short-Term Memory)

LSTM is a specialized Recurrent Neural Network (RNN) architecture designed to learn long-term dependencies in sequential data.

Benefits:

* Handles time-series data efficiently
* Captures historical stock trends
* Produces more accurate predictions
* Reduces short-term forecasting errors

---

## Future Enhancements

* Real-Time Stock Data Integration
* Multi-Stock Comparison
* Portfolio Management System
* Buy/Sell Signal Prediction
* News Sentiment Analysis
* AI Chat Assistant
* Email Alerts & Notifications
* Advanced Analytics Dashboard

---

## Developer

### Sahil Sinha

Bachelor of Computer Applications (BCA)

SAGE University, Bhopal

Frontend Developer | Python Developer | AI & Machine Learning Enthusiast

---

## Academic Purpose

This project is developed for educational and academic purposes to demonstrate the implementation of Artificial Intelligence and Deep Learning techniques in Stock Market Prediction systems.

---

## License

This project is intended for educational and research purposes only.
