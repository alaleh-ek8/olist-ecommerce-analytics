import streamlit as st
import time
import json
from streamlit_lottie import st_lottie
from src.database import get_data
from src.queries import MONTHLY_SALES_QUERY,TOP_CATEGORIES_QUERY,PAYMENT_TYPES_QUERY,QUARTERLY_SALES_QUERY,TOP_CITIES_QUERY,TOP_CUSTOMERS_QUERY,BRAZIL_MAP_QUERY,KPI_QUERY
from src.plots import plot_monthly_sales,plot_top_categories,plot_payment_types,plot_quarterly_sales,plot_top_cities,plot_top_customers,brazil_map
def render_home():
    def welcome_text():
        full_text = (
            "Welcome to the Olist E-Commerce Analytics Dashboard! "
            "This project analyzes over 100,000 real orders from Brazil, "
            "powered by PostgreSQL and interactive Python analytics..."
        )
        for word in full_text:
            yield word
            time.sleep(0.02)

    def load_lottie_file(filepath: str):
        with open(filepath, "r", encoding='utf-8') as f:
            return json.load(f)

    lottie_json = load_lottie_file("Business Analytics.json")
    col_text_metric, col_anim = st.columns([1, 1])
    with col_text_metric:
        st.write_stream(welcome_text())
        st.markdown("<div style='height: 70px;'></div>", unsafe_allow_html=True)
        df_metrics = get_data(KPI_QUERY)
        if not df_metrics.empty:
            metrics = df_metrics.iloc[0].to_dict()
            metric_col1, metric_col2, metric_col3 = st.columns(3)
            with metric_col1:
                st.metric(label="Total Revenue", value=f"${metrics['total_payment_value'] / 1e6:.1f}M")
            with metric_col2:
                st.metric(label="Total Orders", value=f"{int(metrics['number_of_orders']):,}")
            with metric_col3:
                st.metric(label="Avg Order Value (AOV)", value=f"${metrics['avg_order_value']:,.2f}")
        else:
            st.warning("No data found")
    with col_anim:
        if lottie_json:
            st_lottie(lottie_json, height=300, key='coding')
        else:
            st.info("Animation is currently unavailable.")
    st.divider()
    col_text_tools, col_map = st.columns([1, 2])
    with col_text_tools:
        st.subheader("🛠️ Technical Architecture & Stack")
        st.markdown("""
            - **Database & Warehousing:** PostgreSQL hosted locally on WSL2 (Ubuntu), optimized with relational indexing.
            - **Data Ingestion & Pipelines:** SQLAlchemy ORM combined with `psycopg2` for high-performance raw SQL execution.
            - **Data Manipulation & Analytics:** Advanced aggregation and wrangling using Pandas & NumPy.
            - **Interactive Dashboarding:** Streamlit for executive UI components, layout management, and state handling.
            - **Geospatial & Visualizations:** Plotly Express & MapLibre for interactive charts and Brazil regional mapping.
            """)

    with col_map:
        df_brazil_map = get_data(BRAZIL_MAP_QUERY)
        if not df_brazil_map.empty:
            df_valid = df_brazil_map[
                (df_brazil_map["lat"] >= -90) &
                (df_brazil_map["lat"] <= 90) &
                (df_brazil_map["lng"] >= -180) &
                (df_brazil_map["lng"] <= 180)
                ].copy()
            deck_brazil_map = brazil_map(df_valid)
            st.pydeck_chart(deck_brazil_map, use_container_width=True)
        else:
            st.warning("No data found")

def render_macro_trends():
    st.subheader("📅 Macro Trends: Sales & Seasonality Dynamics")
    col_monthly, col_note_monthly = st.columns([2, 1])
    with col_monthly:
        df_monthly = get_data(MONTHLY_SALES_QUERY)
        if not df_monthly.empty:
            fig_monthly = plot_monthly_sales(df_monthly)
            st.plotly_chart(fig_monthly, use_container_width=True)
        else:
            st.warning("No data found")
    with col_note_monthly:
        st.markdown(
            """
            <div style="
                background: rgba(255, 255, 255, 0.9);
                border-left: 5px solid #00c853;
                border-radius: 12px;
                padding: 22px;
                color: #1a1a1a;
                font-size: 14px;
                line-height: 1.7;
                text-align: justify;
                margin-top: 65px;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            ">
                <h4 style="color: #00c853; margin-top: 0; margin-bottom: 12px; font-weight: 700;">
                    💡 Executive Takeaways
                </h4>
                Monthly revenue surged rapidly starting in late 2016, hitting an impressive peak of over 
                <b>$1.3M</b> by November 2017 🚀. 
                Following this milestone, sales entered a steady stabilization phase, holding 
                consistently between <b>$1.0M and $1.16M</b> per month 📈. 
                This stability highlights strong platform maturity and loyalty, though the drop at the 
                very end is simply due to <i>incomplete data for the final month</i> ⚠️. 
                Looking ahead, logistics teams should proactively prepare for these seasonal year-end surges.
            </div>
            """,
            unsafe_allow_html=True,
        )
    col_quarterly, col_note_quarterly = st.columns([2, 1])
    with col_quarterly:
        df_quarterly = get_data(QUARTERLY_SALES_QUERY)
        if not df_quarterly.empty:
            fig_quarterly = plot_quarterly_sales(df_quarterly)
            st.plotly_chart(fig_quarterly, use_container_width=True)
        else:
            st.warning("No data found")
    with col_note_quarterly:
        st.markdown(
            """
            <div style="
                background: rgba(255, 255, 255, 0.9);
                border-left: 5px solid #ff7043;
                border-radius: 12px;
                padding: 22px;
                color: #1a1a1a;
                font-size: 14px;
                line-height: 1.7;
                text-align: justify;
                margin-top: 65px;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            ">
                <h4 style="color: #f4511e; margin-top: 0; margin-bottom: 12px; font-weight: 700;">
                    🍂 Seasonality Insights
                </h4>
                <b>Autumn (Q2)</b> emerges as the ultimate revenue powerhouse, dominating with a staggering <b>$4.2M</b> in sales. 
                Summer (Q1) and Winter (Q3) maintain strong momentum with steady figures at <b>$3.5M</b> and <b>$3.4M</b> respectively. 
                While Spring (Q4) trails at $2.5M, this is largely an artifact of <i>incomplete data for late 2018</i> rather than a slump in organic demand ⚠️. 
                Leadership should concentrate promotional budgets around Q2 to capture maximum seasonal ROI 🎯.
            </div>
        """,
            unsafe_allow_html=True,
        )
    st.divider()

def render_customer_behavior():
    st.subheader("💳 Customer Behavior: Payment Methods & Top Categories")
    col_categories, col_note_categories = st.columns([2, 1])
    with col_categories:
        df_categories = get_data(TOP_CATEGORIES_QUERY)
        if not df_categories.empty:
            fig_categories = plot_top_categories(df_categories)
            st.plotly_chart(fig_categories, use_container_width=True)
        else:
            st.warning("No data found")
    with col_note_categories:
        st.markdown(
            """
            <div style="
                background: rgba(255, 255, 255, 0.9);
                border-left: 5px solid #00897b;
                border-radius: 12px;
                padding: 22px;
                color: #1a1a1a;
                font-size: 14px;
                line-height: 1.7;
                text-align: justify;
                margin-top: 55px;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            ">
                <h4 style="color: #00838f; margin-top: 0; margin-bottom: 12px; font-weight: 700;">
                    🛍️ Category Insights
                </h4>
                <b>Health & Beauty</b> claims the undisputed top spot with over <b>$1.25M</b> in revenue 🏆, 
                closely followed by <b>Watches & Gifts</b> and <b>Home & Bath</b> . 
                This trio confirms that personal care, lifestyle, and gift-oriented items are the platform's primary revenue engines 💎. 
                Merchandising teams should secure inventory depth and launch targeted promotions around these categories to maximize ROI .
            </div>
        """,
            unsafe_allow_html=True,
        )
    col_payments, col_note_payments = st.columns([2, 1])
    with col_payments:
        df_payment = get_data(PAYMENT_TYPES_QUERY)
        if not df_payment.empty:
            fig_payment = plot_payment_types(df_payment)
            st.plotly_chart(fig_payment, use_container_width=True)
        else:
            st.warning("No data found")
    with col_note_payments:
        st.markdown(
            """
            <div style="
                background: rgba(255, 255, 255, 0.9);
                border-left: 5px solid #26a69a;
                border-radius: 12px;
                padding: 22px;
                color: #1a1a1a;
                font-size: 14px;
                line-height: 1.7;
                text-align: justify;
                margin-top: 55px;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            ">
                <h4 style="color: #00897b; margin-top: 0; margin-bottom: 12px; font-weight: 700;">
                    💳 Payment Insights
                </h4>
                <b>Credit cards</b> dominate checkout with a massive <b>73.9%</b> share, followed by <b>Boleto</b> at <b>19%</b> 🛡️. 
                This heavy reliance on digital and installment credit highlights high buyer trust and local preferences 🔒. 
                Finance and engineering teams must ensure zero downtime for credit gateways while maintaining robust support for alternative methods.
            </div>
        """,
            unsafe_allow_html=True,
        )
    st.divider()

def render_regional_performance():
    st.subheader("🌍 Regional Performance & VIP Customers")
    col_top_cities, col_note_top_cities = st.columns([2, 1])
    with col_top_cities:
        df_top_city = get_data(TOP_CITIES_QUERY)
        if not df_top_city.empty:
            fig_top_city = plot_top_cities(df_top_city)
            st.plotly_chart(fig_top_city, use_container_width=True)
        else:
            st.warning("No data found")
    with col_note_top_cities:
        st.markdown(
            """
            <div style="
                background: rgba(255, 255, 255, 0.9);
                border-left: 5px solid #1e88e5;
                border-radius: 12px;
                padding: 22px;
                color: #1a1a1a;
                font-size: 14px;
                line-height: 1.7;
                text-align: justify;
                margin-top: 90px;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            ">
                <h4 style="color: #1565c0; margin-top: 0; margin-bottom: 12px; font-weight: 700;">
                    🏙️ Regional Insights
                </h4>
                <b>Sao Paulo</b> is the undisputed commercial powerhouse, generating over <b>$2.2M</b> (13.76% share) 🏆, 
                followed by <b>Rio de Janeiro</b> at 7.3% 🥈. 
                This high geographic concentration highlights metropolitan areas as the primary volume drivers. 
                Logistics teams should focus warehouse hubs in these key cities to slash delivery times and costs.
            </div>
        """,
            unsafe_allow_html=True,
        )
    col_top_customers, col_note_top_customers = st.columns([2, 1])
    with col_top_customers:
        df_top_customers = get_data(TOP_CUSTOMERS_QUERY)
        if not df_top_customers.empty:
            fig_top_customers = plot_top_customers(df_top_customers)
            st.plotly_chart(fig_top_customers, use_container_width=True)
        else:
            st.warning("No data found")
    with col_note_top_customers:
        st.markdown(
            """
            <div style="
                background: rgba(255, 255, 255, 0.9);
                border-left: 5px solid #ffb300;
                border-radius: 12px;
                padding: 22px;
                color: #1a1a1a;
                font-size: 14px;
                line-height: 1.7;
                text-align: justify;
                margin-top: 100px;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            ">
                <h4 style="color: #ff8f00; margin-top: 0; margin-bottom: 12px; font-weight: 700;">
                    👑 VIP Customer Insights
                </h4>
                <b>Top VIP buyers</b> drive massive revenue, with the #1 customer exceeding 
                <b style="color: #e65100;">$13.7K</b> in spend 💎. 
                Remarkably, this top value comes from just <b>1 high-ticket order</b>, showing ultra-high basket sizes rather than frequent shoppings. 
                CRM teams should launch exclusive concierge and VIP loyalty programs to nurture these high-value accounts 🎯.
            </div>
        """,
            unsafe_allow_html=True,
        )
