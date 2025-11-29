# Auto-Analyst: GenAI Business Intelligence Platform

Auto-Analyst is an end-to-end data analytics platform that automates the lifecycle of business reporting. It combines **Pandas** for rigorous data profiling, **Plotly** for interactive visualization, and **Llama 3 (via Groq)** to act as an autonomous "AI Chief Data Officer".

## 🚀 Key Features

* **Automated Data Health Check:** Instantly detects schema inconsistencies, missing values, and data types from raw CSV files.
* **Dynamic Visualization Engine:** Automatically generates histograms, bar charts, and scatter plots based on the detected data types.
* **AI Executive Reporting:** Uses Llama 3 to analyze statistical metadata (JSON) and write professional business insights and recommendations.
* **Conversational Analytics:** Includes a "Chat with Data" feature to answer specific business questions using natural language.

## 📸 Demo Gallery

### 1. Data Health & Profiling
*Automatically validates schema, detects nulls, and audits data quality.*
![Data Health](assets/1_data_health.png)

### 2. Deep Visualization Dashboard
*Interactive distribution analysis and categorical breakdowns generated automatically.*
![Visualization](assets/2_deep_viz.png)

### 3. Multivariate Analysis
*Advanced scatter plots to identify clusters and trends across multiple variables.*
![Scatter Plot](assets/3_scatter_plot.png)

### 4. Correlation Analysis
*Statistical heatmap to identify relationships between numerical variables.*
![Correlations](assets/4_correlations.png)

### 5. AI Executive Report & Chat
*Llama 3 generating strategic insights and answering specific business questions.*
![AI Report](assets/5_ai_agent.png)

## 🛠️ Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/tonih23/auto-analyst-platform.git](https://github.com/tonih23/auto-analyst-platform.git)
    cd auto-analyst-platform
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application:**
    ```bash
    streamlit run app.py
    ```

---
*Developed with Python, Streamlit, and Large Language Models.*