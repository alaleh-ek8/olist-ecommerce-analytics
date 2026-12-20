# 📊 Olist E-Commerce Analytics Dashboard

An interactive, end-to-end business intelligence dashboard built to analyze and extract actionable insights from the **Brazilian Olist E-Commerce dataset** (over 100,000 real orders between 2016 and 2018).

🔗 **Live Demo:** [olist-ecommerce-analytics-ala.streamlit.app](https://olist-ecommerce-analytics-ala.streamlit.app/)

---

## 🚀 Overview & Business Value

This project bridges the gap between raw database records and executive decision-making. By consolidating multiple relational tables into optimized SQLite queries, the dashboard provides a clear overview of:
- **Sales & Revenue Dynamics:** Monthly revenue trends, Average Order Value (AOV), and seasonality.
- **Logistics & Delivery Performance:** Actual delivery times vs. estimated deadlines across Brazilian states.
- **Customer & Seller Insights:** Geographic distribution, repeat customer patterns, and product category rankings.

---

## 🛠️ Tech Stack & Architecture

- **Language:** Python 3.10+
- **Database & Querying:** SQLite, SQL queries with indexing optimization
- **Data Manipulation:** Pandas, NumPy
- **Interactive UI & Deployment:** Streamlit, Streamlit Community Cloud
- **Visualization:** Plotly / Matplotlib / Seaborn, Streamlit Lottie

---

## 📁 Repository Structure
```text
├── src/                      # Optimized database queries and analytical scripts
├── Business Analytics.json   # Lottie animation asset for UI
├── app.py                    # Main Streamlit application entrypoint
├── requirements.txt          # Python dependencies
├── .gitignore                # Ignored files and local environments
└── README.md                 # Project documentation```

---

⚡ Key Analytical Insights
1.Revenue Concentration: A significant portion of revenue is driven by top southeastern states (SP, RJ, MG).
2.Logistics Bottlenecks: Discrepancies between estimated and actual delivery dates highlight specific regional shipping bottlenecks.
3.Category Profitability: Identified high-volume vs. high-margin product categories to help optimize marketing focus.

---

💻 Local Setup & Installation
Clone the repository and run the application locally:
# 1. Clone the repo
git clone https://github.com/alaleh-ek8/olist-ecommerce-analytics.git
cd olist-ecommerce-analytics

# 2. Create and activate a virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the Streamlit app
streamlit run app.py

---

🔮 Upcoming Roadmap: Machine Learning Integration
• [ ] Delivery Delay Classification: Train a gradient boosted decision tree (LightGBM / XGBoost) to predict order delivery delays before shipping.
• [ ] Feature Engineering Pipeline: End-to-end scikit-learn preprocessing pipeline for categorical and geolocation features.
• [ ] Model Serving in Streamlit: Interactive form for users to predict delivery risk in real-time.

---

👤 Author
• Alaleh - GitHub Profile
