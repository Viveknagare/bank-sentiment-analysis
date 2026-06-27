# 🏦 Bank Sentiment Analysis & Intelligence Dashboard

## Output Datasets
Please find the cleaned dataset in data/processed/cleaned_data.csv
Please find the classified dataset in data/processed/classified_data.csv

## 📌 Project Overview

This project focuses on analyzing financial news articles in the BFSI (Banking, Financial Services, and Insurance) domain and classifying them into structured business drivers using Large Language Models (LLMs).

The goal is to transform unstructured financial text into **actionable business intelligence**, helping organizations understand key reputation and strategic drivers behind news coverage.

An interactive **Streamlit dashboard** is built on top of the processed dataset to enable exploration of insights.

---

## 🎯 Objectives

- Convert unstructured financial news into structured insights
- Classify articles into predefined business drivers and sub-drivers
- Generate explainable AI-based reasoning for each classification
- Build an interactive dashboard for exploration and decision-making

---

## 🧠 Key Features

### 1. Data Preprocessing
- Removal of duplicate records
- Handling missing values
- Text normalization and cleaning
- Creation of unified `content` field for LLM input

### 2. LLM-Based Classification
Each article is classified using GPT-4.1-mini into:
- **Driver**
- **Sub Driver**
- **Sentiment**
- **Reason (≤ 30 words explanation)**

### 3. Business Driver Taxonomy
- Brand Perception
- Product Strategy
- Brand Visibility & Marketing
- User Experience
- Responsible Business Practices

### 4. Interactive Dashboard (Streamlit)
- KPI metrics (total records, driver count, dominant driver)
- Driver distribution visualization
- Filter-based exploration
- Reason-level drill-down analysis

---

## 🏗️ Project Architecture
Raw Dataset (Excel)
↓
Data Preprocessing (cleaning, deduplication)
↓
Content Creation (LLM-ready text)
↓
GPT-based Classification (OpenAI API)
↓
Structured Dataset (CSV)
↓
Streamlit Dashboard (Insights & Visualization)


---

## 📁 Project Structure
Bank-Sentiment-Analysis/
├── src/
│ ├── preprocess.py
│ └── classify.py
| └── Dashboard.py
│
├── data/
│ ├── raw/
│ │ └── Dataset.xlsx
│ └── processed/
│   └── classified_dataset.csv
|   └── cleaned_dataset.csv
│
├── requirements.txt
├── README.md
└── methodology.pdf

---

## 🚀 How to Run the Project

### 1. Clone Repository
```bash
git clone https://github.com/<your-username>/bank-sentiment-analysis.git
cd bank-sentiment-analysis


### 2. Create Virtual Environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

### 3. Install Dependencies
pip install -r requirements.txt

### 4. Run Preprocessing
python src/preprocess.py

### 5. Run Classification
python src/classify.py

### 6. Launch Dashboard
streamlit run src/dashboard.py

### 7. Output
Cleaned dataset
Classified dataset with drivers & reasons
Interactive dashboard for insights

### 8. Tech Stack
Python
Pandas
OpenAI GPT-4.1-mini
Streamlit
Plotly
Excel / CSV processing

## 9. Methodology
Detailed methodology is available in `methodology.pdf`