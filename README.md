# Review_radar_miniproject_1
## Brief Description

Review Radar is an AI-powered web application designed to detect fake reviews on Amazon product pages in real time. The system extracts live reviews from Amazon products using the RapidAPI Amazon Data Scraper API and applies a Machine Learning model based on Natural Language Processing (NLP) techniques to classify reviews as **Genuine** or **Fake**.

The application calculates a **Trust Score** based on review authenticity and displays detailed classification results through an interactive Streamlit dashboard. The project helps consumers make informed purchasing decisions by identifying potentially deceptive or manipulated reviews.

---

# Technology Stack and Tools Used

## Programming Language

- Python 3.14

## Frontend / Web Framework

- Streamlit

## Machine Learning & NLP

- Scikit-Learn

- TF-IDF Vectorization

- Logistic Regression

- NLTK

## Data Processing

- Pandas

- NumPy

## API & Networking

- Requests Library

- RapidAPI Amazon Data Scraper API

## Model Serialization

- Joblib

## Development Environment

- Visual Studio Code

- Git & GitHub

---

# Features and Functionalities Implemented

## Core Features

- Real-time Amazon review extraction using product URLs

- Automatic ASIN extraction from Amazon links

- Fake vs Genuine review classification

- Trust Score calculation

- Verdict Breakdown dashboard

- Interactive review analysis table

- Responsive Streamlit web interface

## Machine Learning Features

- Text preprocessing pipeline

- TF-IDF feature extraction

- Logistic Regression classifier

- Confidence-based prediction system

- Real-time inference

## User Interface Features

- URL input field for Amazon products

- Analyze Reviews button

- Color-coded Trust Score indicator

- Review classification table

- Genuine/Fake review counters

- Interactive dashboard with metrics

## Error Handling

- Invalid URL detection

- API error handling

- Empty review handling

- Graceful failure messages

---

# Project Workflow

1. User enters Amazon product URL

2. System extracts ASIN

3. API request sent to RapidAPI

4. Reviews fetched in JSON format

5. Text preprocessing applied

6. TF-IDF vectorization performed

7. Logistic Regression model predicts authenticity

8. Trust Score generated

9. Results displayed on dashboard

---

# Machine Learning Details

## Feature Extraction

- TF-IDF (Term Frequency–Inverse Document Frequency)

## Classification Algorithm

- Logistic Regression with L2 Regularization

## Output Labels

- CG → Genuine Review

- OR → Fake Review

## Performance Metrics

- Accuracy: 87.4%

- Fake Review F1-Score: 87.6%

- Average Response Time: 8.3 seconds
