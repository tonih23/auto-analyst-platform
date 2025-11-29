import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from groq import Groq
from datetime import datetime, timedelta

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(
    page_title="Auto-Analyst Enterprise Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS  ---
st.markdown("""
    <style>
    /* Estilo para las métricas (Tarjetas) */
    div[data-testid="metric-container"] {
        background-color: #ffffff; /* Fondo blanco */
        border: 1px solid #e0e0e0;
        padding: 15px;
        border-radius: 10px;
        color: #000000; /* Forzar texto negro */
        box-shadow: 2px 2px 5px rgba(0,0,0,0.05);
    }
    
    /* Forzar color de la etiqueta (Label) de la métrica */
    div[data-testid="metric-container"] > label {
        color: #555555 !important; 
        font-weight: bold;
    }

    /* Forzar color del valor (Value) de la métrica */
    div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
        color: #000000 !important;
    }

    /* Pestañas */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 4px 4px 0px 0px;
        padding-top: 10px;
        padding-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- GENERADOR DE DATOS (Mismo de antes) ---
def generate_dummy_data(rows=1000):
    products = ['Laptop Pro', 'Smartphone X', 'Monitor 4K', 'Headphones', 'Tablet Air', 'Smart Watch']
    regions = ['North America', 'Europe', 'Asia Pacific', 'Latin America']
    categories = ['Electronics', 'Accessories', 'Hardware']
    
    dates = [datetime.today() - timedelta(days=x) for x in range(rows)]
    
    data = {
        'Order_ID': [f"ORD-{1000+i}" for i in range(rows)],
        'Date': dates,
        'Region': np.random.choice(regions, rows),
        'Product': np.random.choice(products, rows),
        'Category': np.random.choice(categories, rows),
        'Units_Sold': np.random.randint(1, 50, rows),
        'Unit_Price': np.random.uniform(50.0, 2000.0, rows).round(2),
        'Customer_Rating': np.random.randint(1, 6, rows),
        'Delivery_Days': np.random.randint(1, 14, rows)
    }
    
    df = pd.DataFrame(data)
    df['Total_Sales'] = df['Units_Sold'] * df['Unit_Price']
    
    # Errores intencionados
    df.loc[0:10, 'Region'] = None 
    df.loc[20:25, 'Units_Sold'] = 0
    
    return df

# --- FUNCIÓN IA GENÉRICA ---
def query_llm(prompt, api_key):
    if not api_key:
        return "⚠️ Please provide a Groq API Key in the sidebar."
    try:
        client = Groq(api_key=api_key)
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.3-70b-versatile",
            temperature=0.5,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"❌ Error: {e}"

# --- MAIN APP ---
def main():
    # --- SIDEBAR ---
    with st.sidebar:
        st.title("🚀 Auto-Analyst v3.0")
        st.caption("Enterprise AI Business Intelligence")
        st.divider()
        
        api_key = st.text_input("Groq API Key 🔑", type="password", help="Required for AI features")
        
        st.subheader("Data Source")
        data_source = st.radio("Select Input:", ["Use Demo Data", "Upload CSV File"])
        
        st.info("💡 This agent uses Pandas for profiling and Llama 3 for reasoning.")

    # --- DATA LOADING ---
    df = None
    if data_source == "Use Demo Data":
        if 'demo_data' not in st.session_state:
            with st.spinner("Generating Enterprise Dataset..."):
                st.session_state.demo_data = generate_dummy_data()
        df = st.session_state.demo_data
    elif data_source == "Upload CSV File":
        uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
        if uploaded_file:
            df = pd.read_csv(uploaded_file)

    # --- CONTENT ---
    if df is not None:
        # Detectar columnas
        num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        cat_cols = df.select_dtypes(include=['object']).columns.tolist()
        
        st.success(f"✅ Data Loaded: {df.shape[0]} rows, {df.shape[1]} columns")

        tab1, tab2, tab3, tab4 = st.tabs([
            "🔍 Data Health", 
            "📊 Deep Visualization", 
            "🌡️ Correlations",
            "🤖 AI Analyst"
        ])
        
        # --- TAB 1: DATA HEALTH ---
        with tab1:
            st.subheader("Data Quality Audit")
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Rows", df.shape[0])
            c1.metric("Columns", df.shape[1])
            c1.metric("Missing Values", df.isnull().sum().sum())
            c1.metric("Duplicates", df.duplicated().sum())
            
            # Tipos de columnas
            c2.metric("Numeric Features", len(num_cols))
            c3.metric("Categorical Features", len(cat_cols))
            
            st.divider()
            
            col_l, col_r = st.columns([2, 1])
            with col_l:
                st.markdown("##### Schema & Sample")
                st.dataframe(df.head(5), use_container_width=True)
            
            with col_r:
                st.markdown("##### Null Value Heatmap")
                if df.isnull().sum().sum() > 0:
                    st.warning("⚠️ Missing values detected.")
                    st.dataframe(df.isnull().sum()[df.isnull().sum() > 0], use_container_width=True)
                else:
                    st.success("Clean Dataset: No nulls.")

        # --- TAB 2: VISUALIZATION ---
        with tab2:
            st.subheader("Exploratory Data Analysis")
            
            c_viz1, c_viz2 = st.columns(2)
            
            with c_viz1:
                st.markdown("##### 📊 Distribution Analysis")
                if num_cols:
                    x_val = st.selectbox("Variable for Histogram", num_cols)
                    fig = px.histogram(df, x=x_val, nbins=30, title=f"Distribution of {x_val}", color_discrete_sequence=['#4e79a7'])
                    st.plotly_chart(fig, use_container_width=True)
            
            with c_viz2:
                st.markdown("##### 🥧 Categorical Breakdown")
                if cat_cols:
                    cat_val = st.selectbox("Category for Bar Chart", cat_cols)
                    top_n = df[cat_val].value_counts().head(10).reset_index()
                    top_n.columns = [cat_val, 'Count'] # Renombrar para plotly
                    fig = px.bar(top_n, x=cat_val, y='Count', title=f"Top 10 {cat_val}", color='Count', color_continuous_scale='Teal')
                    st.plotly_chart(fig, use_container_width=True)

            st.divider()
            st.markdown("##### 💠 Multivariate Scatter Plot")
            if len(num_cols) >= 2:
                c_sc1, c_sc2, c_sc3 = st.columns(3)
                sc_x = c_sc1.selectbox("X Axis", num_cols, index=0)
                sc_y = c_sc2.selectbox("Y Axis", num_cols, index=1 if len(num_cols)>1 else 0)
                sc_col = c_sc3.selectbox("Color By", cat_cols if cat_cols else None)
                
                fig_sc = px.scatter(df, x=sc_x, y=sc_y, color=sc_col, title=f"{sc_y} vs {sc_x}", hover_data=df.columns)
                st.plotly_chart(fig_sc, use_container_width=True)

        # --- TAB 3: CORRELATIONS  ---
        with tab3:
            st.subheader("Statistical Correlations")
            st.markdown("Understand relationships between numerical variables.")
            
            if len(num_cols) > 1:
                corr_matrix = df[num_cols].corr()
                fig_corr = px.imshow(corr_matrix, text_auto=True, color_continuous_scale='RdBu_r', title="Correlation Heatmap")
                st.plotly_chart(fig_corr, use_container_width=True)
                
                st.info("💡 **Tip:** Values close to 1 (Red) mean strong positive correlation. Values close to -1 (Blue) mean strong negative correlation.")
            else:
                st.warning("Not enough numeric columns for correlation analysis.")

        # --- TAB 4: AI ANALYST  ---
        with tab4:
            st.header("🤖 AI Chief Data Officer")
            
            # Preparar contexto reducido para la IA
            stats_desc = df.describe().to_json()
            context = f"Dataset Shape: {df.shape}. Numeric Stats: {stats_desc}. Columns: {list(df.columns)}"
            
            col_ai1, col_ai2 = st.columns([1, 1])
            
            with col_ai1:
                st.subheader("📄 Automated Executive Report")
                if st.button("Generate Full Report"):
                    with st.spinner("Writing report..."):
                        prompt_report = f"""
                        Act as a Senior Data Analyst. Write a structured executive summary based on these stats: {context}.
                        Include: 1. Executive Summary, 2. Key Trends (Bullet points), 3. Recommendations.
                        """
                        report = query_llm(prompt_report, api_key)
                        st.markdown(report)
            
            with col_ai2:
                st.subheader("💬 Chat with your Data")
                user_q = st.text_input("Ask a specific question about the data:", placeholder="e.g., Which region has the highest sales?")
                if user_q:
                    with st.spinner("Reasoning..."):
                        prompt_chat = f"""
                        Context: {context}
                        User Question: {user_q}
                        Answer concise and based ONLY on the provided stats.
                        """
                        answer = query_llm(prompt_chat, api_key)
                        st.success(answer)

    else:
        st.info("👈 Please upload a file or generate demo data to start.")

if __name__ == "__main__":
    main()