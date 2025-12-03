import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
import sys

# Add app folder to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.models.predictor import CustomerChurnPredictor, EmployeeBurnoutPredictor
from app.utils.data_generator import generate_customer_data, generate_employee_data

# Page config
st.set_page_config(
    page_title="SENTINEL",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'customer_data' not in st.session_state:
    st.session_state.customer_data = None
if 'employee_data' not in st.session_state:
    st.session_state.employee_data = None
if 'predictions_made' not in st.session_state:
    st.session_state.predictions_made = False
if 'customer_predictor' not in st.session_state:
    st.session_state.customer_predictor = CustomerChurnPredictor()
if 'employee_predictor' not in st.session_state:
    st.session_state.employee_predictor = EmployeeBurnoutPredictor()
if 'current_page' not in st.session_state:
    st.session_state.current_page = "Dashboard"

# Premium Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        border-right: 1px solid rgba(255,255,255,0.1);
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: #ffffff;
    }
    
    .logo-container {
        text-align: center;
        padding: 2rem 1rem;
        border-bottom: 1px solid rgba(255,255,255,0.1);
        margin-bottom: 1rem;
    }
    
    .logo-text {
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: 3px;
    }
    
    .logo-subtitle {
        color: rgba(255,255,255,0.6);
        font-size: 0.75rem;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-top: 0.5rem;
    }
    
    .page-header {
        margin-bottom: 2rem;
    }
    
    .page-title {
        font-size: 2.5rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 0.5rem;
    }
    
    .page-subtitle {
        color: rgba(255,255,255,0.6);
        font-size: 1rem;
    }
    
    .metric-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1.5rem;
        margin-bottom: 2rem;
    }
    
    .metric-card {
        background: rgba(255,255,255,0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 1.75rem;
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        border-color: rgba(102, 126, 234, 0.5);
        box-shadow: 0 10px 40px rgba(102, 126, 234, 0.2);
    }
    
    .metric-icon {
        width: 50px;
        height: 50px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
        margin-bottom: 1rem;
    }
    
    .metric-icon.purple { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
    .metric-icon.red { background: linear-gradient(135deg, #ff6b6b 0%, #ee5a5a 100%); }
    .metric-icon.orange { background: linear-gradient(135deg, #ffa502 0%, #ff7f50 100%); }
    .metric-icon.green { background: linear-gradient(135deg, #2ed573 0%, #17c0eb 100%); }
    
    .metric-value {
        font-size: 2.25rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 0.25rem;
    }
    
    .metric-label {
        color: rgba(255,255,255,0.6);
        font-size: 0.875rem;
        font-weight: 500;
    }
    
    .metric-change {
        font-size: 0.8rem;
        margin-top: 0.5rem;
        padding: 0.25rem 0.5rem;
        border-radius: 20px;
        display: inline-block;
    }
    
    .metric-change.positive { background: rgba(46, 213, 115, 0.2); color: #2ed573; }
    .metric-change.negative { background: rgba(255, 107, 107, 0.2); color: #ff6b6b; }
    
    .glass-card {
        background: rgba(255,255,255,0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    }
    
    .card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1.5rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid rgba(255,255,255,0.1);
    }
    
    .card-title {
        font-size: 1.25rem;
        font-weight: 600;
        color: #ffffff;
    }
    
    .alert-item {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 16px;
        padding: 1.25rem;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 1rem;
        transition: all 0.3s ease;
    }
    
    .alert-item:hover {
        background: rgba(255,255,255,0.06);
        border-color: rgba(255,255,255,0.15);
        transform: translateX(5px);
    }
    
    .alert-item.high { border-left: 4px solid #ff6b6b; }
    .alert-item.medium { border-left: 4px solid #ffa502; }
    .alert-item.low { border-left: 4px solid #2ed573; }
    
    .alert-avatar {
        width: 48px;
        height: 48px;
        border-radius: 12px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 600;
        color: white;
        font-size: 1.1rem;
    }
    
    .alert-content {
        flex: 1;
    }
    
    .alert-name {
        font-weight: 600;
        color: #ffffff;
        font-size: 1rem;
        margin-bottom: 0.25rem;
    }
    
    .alert-reason {
        color: rgba(255,255,255,0.6);
        font-size: 0.85rem;
    }
    
    .alert-score {
        font-size: 1.5rem;
        font-weight: 700;
    }
    
    .alert-score.high { color: #ff6b6b; }
    .alert-score.medium { color: #ffa502; }
    .alert-score.low { color: #2ed573; }
    
    .upload-zone {
        border: 2px dashed rgba(102, 126, 234, 0.5);
        border-radius: 20px;
        padding: 3rem;
        text-align: center;
        background: rgba(102, 126, 234, 0.05);
        transition: all 0.3s ease;
        margin-bottom: 1rem;
    }
    
    .upload-zone:hover {
        border-color: #667eea;
        background: rgba(102, 126, 234, 0.1);
    }
    
    .upload-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    .upload-text {
        color: rgba(255,255,255,0.8);
        font-size: 1.1rem;
        margin-bottom: 0.5rem;
    }
    
    .upload-hint {
        color: rgba(255,255,255,0.5);
        font-size: 0.875rem;
    }
    
    .welcome-card {
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.2) 0%, rgba(118, 75, 162, 0.2) 100%);
        border: 1px solid rgba(102, 126, 234, 0.3);
        border-radius: 24px;
        padding: 3rem;
        text-align: center;
        margin: 2rem 0;
    }
    
    .welcome-title {
        font-size: 2rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 1rem;
    }
    
    .welcome-text {
        color: rgba(255,255,255,0.7);
        font-size: 1.1rem;
        margin-bottom: 2rem;
        max-width: 600px;
        margin-left: auto;
        margin-right: auto;
    }
    
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1.5rem;
        margin-top: 2rem;
    }
    
    .feature-card {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        background: rgba(255,255,255,0.06);
        transform: translateY(-5px);
        border-color: rgba(102, 126, 234, 0.3);
    }
    
    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }
    
    .feature-title {
        font-size: 1.1rem;
        font-weight: 600;
        color: #ffffff;
        margin-bottom: 0.5rem;
    }
    
    .feature-desc {
        color: rgba(255,255,255,0.5);
        font-size: 0.9rem;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 12px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
    }
    
    div[data-testid="stMetricValue"] {
        color: #ffffff;
        font-size: 2rem;
        font-weight: 700;
    }
    
    div[data-testid="stMetricLabel"] {
        color: rgba(255,255,255,0.6);
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
        background: rgba(255,255,255,0.05);
        padding: 0.5rem;
        border-radius: 16px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        color: rgba(255,255,255,0.6);
        border-radius: 12px;
        padding: 0.75rem 1.5rem;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    .stSelectbox > div > div {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 12px;
    }
    
    .stSlider > div > div > div {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
with st.sidebar:
    st.markdown("""
    <div class="logo-container">
        <div class="logo-text">SENTINEL</div>
        <div class="logo-subtitle">Predictive Intelligence</div>
    </div>
    """, unsafe_allow_html=True)
    
    menu_items = [
        ("🏠", "Dashboard"),
        ("📤", "Upload Data"),
        ("🔮", "Predictions"),
        ("📊", "Analytics"),
        ("⚡", "Actions"),
        ("⚙️", "Settings")
    ]
    
    menu = st.radio(
        "Navigation",
        [item[1] for item in menu_items],
        format_func=lambda x: f"{dict([(i[1], i[0]) for i in menu_items])[x]}  {x}",
        label_visibility="collapsed"
    )
    
    st.divider()
    
    if st.session_state.customer_data is not None or st.session_state.employee_data is not None:
        st.markdown("### 📈 Quick Stats")
        if st.session_state.customer_data is not None:
            st.markdown(f"**Customers:** {len(st.session_state.customer_data):,}")
        if st.session_state.employee_data is not None:
            st.markdown(f"**Employees:** {len(st.session_state.employee_data):,}")


# ============== DASHBOARD PAGE ==============
if menu == "Dashboard":
    st.markdown("""
    <div class="page-header">
        <div class="page-title">Dashboard</div>
        <div class="page-subtitle">Real-time overview of your retention metrics</div>
    </div>
    """, unsafe_allow_html=True)
    
    has_data = st.session_state.customer_data is not None or st.session_state.employee_data is not None
    
    if not has_data:
        st.markdown("""
        <div class="welcome-card">
            <div class="welcome-title">👋 Welcome to SENTINEL</div>
            <div class="welcome-text">
                Predict customer churn and employee burnout before it happens. 
                Upload your data or generate sample data to get started.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📤  Upload Your Data", use_container_width=True):
                pass
        with col2:
            if st.button("🎲  Generate Sample Data", use_container_width=True, type="primary"):
                with st.spinner("Generating sample data..."):
                    st.session_state.customer_data = generate_customer_data(500)
                    st.session_state.employee_data = generate_employee_data(200)
                st.success("✅ Sample data generated! Now go to Predictions to analyze.")
                st.rerun()
        
        st.markdown("""
        <div class="feature-grid">
            <div class="feature-card">
                <div class="feature-icon">🔮</div>
                <div class="feature-title">AI Predictions</div>
                <div class="feature-desc">XGBoost-powered risk scoring</div>
            </div>
            <div class="feature-card">
                <div class="feature-icon">🎯</div>
                <div class="feature-title">Explainable AI</div>
                <div class="feature-desc">Understand why predictions are made</div>
            </div>
            <div class="feature-card">
                <div class="feature-icon">⚡</div>
                <div class="feature-title">Smart Actions</div>
                <div class="feature-desc">Get personalized recommendations</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    else:
        total_records = 0
        high_risk = medium_risk = low_risk = 0
        
        if st.session_state.customer_data is not None:
            total_records += len(st.session_state.customer_data)
            if 'risk_level' in st.session_state.customer_data.columns:
                high_risk += len(st.session_state.customer_data[st.session_state.customer_data['risk_level'] == 'High'])
                medium_risk += len(st.session_state.customer_data[st.session_state.customer_data['risk_level'] == 'Medium'])
                low_risk += len(st.session_state.customer_data[st.session_state.customer_data['risk_level'] == 'Low'])
        
        if st.session_state.employee_data is not None:
            total_records += len(st.session_state.employee_data)
            if 'risk_level' in st.session_state.employee_data.columns:
                high_risk += len(st.session_state.employee_data[st.session_state.employee_data['risk_level'] == 'High'])
                medium_risk += len(st.session_state.employee_data[st.session_state.employee_data['risk_level'] == 'Medium'])
                low_risk += len(st.session_state.employee_data[st.session_state.employee_data['risk_level'] == 'Low'])
        
        st.markdown(f"""
        <div class="metric-grid">
            <div class="metric-card">
                <div class="metric-icon purple">📊</div>
                <div class="metric-value">{total_records:,}</div>
                <div class="metric-label">Total Records</div>
                <div class="metric-change positive">+23 this week</div>
            </div>
            <div class="metric-card">
                <div class="metric-icon red">🔴</div>
                <div class="metric-value">{high_risk}</div>
                <div class="metric-label">High Risk</div>
                <div class="metric-change negative">Needs attention</div>
            </div>
            <div class="metric-card">
                <div class="metric-icon orange">🟡</div>
                <div class="metric-value">{medium_risk}</div>
                <div class="metric-label">Medium Risk</div>
                <div class="metric-change positive">Monitor closely</div>
            </div>
            <div class="metric-card">
                <div class="metric-icon green">🟢</div>
                <div class="metric-value">{low_risk}</div>
                <div class="metric-label">Low Risk</div>
                <div class="metric-change positive">Healthy</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        if st.session_state.predictions_made:
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("""
                <div class="glass-card">
                    <div class="card-title">📈 Risk Distribution</div>
                </div>
                """, unsafe_allow_html=True)
                
                risk_data = pd.DataFrame({
                    'Risk Level': ['High', 'Medium', 'Low'],
                    'Count': [high_risk, medium_risk, low_risk]
                })
                fig = px.pie(risk_data, values='Count', names='Risk Level',
                             color='Risk Level',
                             color_discrete_map={'High':'#ff6b6b', 'Medium':'#ffa502', 'Low':'#2ed573'},
                             hole=0.6)
                fig.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font_color='rgba(255,255,255,0.8)',
                    showlegend=True,
                    legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5),
                    margin=dict(t=20, b=20, l=20, r=20)
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("""
                <div class="glass-card">
                    <div class="card-title">📊 Risk Score Distribution</div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.session_state.customer_data is not None and 'risk_score' in st.session_state.customer_data.columns:
                    fig = px.histogram(st.session_state.customer_data, x='risk_score', nbins=20,
                                       color_discrete_sequence=['#667eea'])
                    fig.update_layout(
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font_color='rgba(255,255,255,0.8)',
                        xaxis=dict(gridcolor='rgba(255,255,255,0.1)', title='Risk Score (%)'),
                        yaxis=dict(gridcolor='rgba(255,255,255,0.1)', title='Count'),
                        margin=dict(t=20, b=20, l=20, r=20)
                    )
                    st.plotly_chart(fig, use_container_width=True)
                elif st.session_state.employee_data is not None and 'risk_score' in st.session_state.employee_data.columns:
                    fig = px.histogram(st.session_state.employee_data, x='risk_score', nbins=20,
                                       color_discrete_sequence=['#667eea'])
                    fig.update_layout(
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font_color='rgba(255,255,255,0.8)',
                        xaxis=dict(gridcolor='rgba(255,255,255,0.1)', title='Risk Score (%)'),
                        yaxis=dict(gridcolor='rgba(255,255,255,0.1)', title='Count'),
                        margin=dict(t=20, b=20, l=20, r=20)
                    )
                    st.plotly_chart(fig, use_container_width=True)
            
            # Alerts Section
            st.markdown("""
            <div class="glass-card">
                <div class="card-title">🚨 High Risk Alerts</div>
            </div>
            """, unsafe_allow_html=True)
            
            # Get top risk from whichever dataset has predictions
            top_risk = None
            if st.session_state.customer_data is not None and 'risk_score' in st.session_state.customer_data.columns:
                top_risk = st.session_state.customer_data.nlargest(5, 'risk_score')
            elif st.session_state.employee_data is not None and 'risk_score' in st.session_state.employee_data.columns:
                top_risk = st.session_state.employee_data.nlargest(5, 'risk_score')
            
            if top_risk is not None and len(top_risk) > 0:
                for _, row in top_risk.iterrows():
                    risk_class = str(row.get('risk_level', 'high')).lower()
                    
                    # Get name or ID
                    name = row.get('name', row.get('customer_id', row.get('employee_id', 'Unknown')))
                    if isinstance(name, str) and ' ' in name:
                        initials = ''.join([n[0].upper() for n in name.split()[:2]])
                    else:
                        initials = str(name)[:2].upper()
                    
                    # Build reason string dynamically
                    reasons = []
                    if 'days_since_last_purchase' in row:
                        reasons.append(f"Inactive for {int(row['days_since_last_purchase'])} days")
                    if 'email_open_rate' in row:
                        reasons.append(f"Email open rate: {float(row['email_open_rate'])*100:.0f}%")
                    if 'avg_hours_per_week' in row:
                        reasons.append(f"Avg hours/week: {float(row['avg_hours_per_week']):.1f}")
                    if 'department' in row:
                        reasons.append(f"Dept: {row['department']}")
                    reason_text = ' • '.join(reasons) if reasons else "High risk detected"
                    
                    st.markdown(f"""
                    <div class="alert-item {risk_class}">
                        <div class="alert-avatar">{initials}</div>
                        <div class="alert-content">
                            <div class="alert-name">{name}</div>
                            <div class="alert-reason">{reason_text}</div>
                        </div>
                        <div class="alert-score {risk_class}">{row['risk_score']:.0f}%</div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("No high risk alerts yet. Run predictions to see alerts.")
        else:
            st.markdown("""
            <div class="glass-card" style="text-align: center; padding: 3rem;">
                <div style="font-size: 3rem; margin-bottom: 1rem;">🔮</div>
                <div style="color: #ffffff; font-size: 1.25rem; margin-bottom: 0.5rem;">No predictions yet</div>
                <div style="color: rgba(255,255,255,0.5);">Go to the Predictions tab to analyze your data</div>
            </div>
            """, unsafe_allow_html=True)


# ============== UPLOAD PAGE ==============
elif menu == "Upload Data":
    st.markdown("""
    <div class="page-header">
        <div class="page-title">Upload Data</div>
        <div class="page-subtitle">Import your customer or employee data</div>
    </div>
    """, unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["📁 Upload File", "🎲 Generate Sample"])
    
    with tab1:
        data_type = st.radio("Data Type", ["👥 Customer Data", "👔 Employee Data"], horizontal=True)
        
        st.markdown("""
        <div class="upload-zone">
            <div class="upload-icon">📁</div>
            <div class="upload-text">Drag and drop your file here</div>
            <div class="upload-hint">Supports CSV and Excel files</div>
        </div>
        """, unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader("Choose file", type=['csv', 'xlsx'], label_visibility="collapsed")
        
        if uploaded_file:
            try:
                if uploaded_file.name.endswith('.csv'):
                    df = pd.read_csv(uploaded_file)
                else:
                    df = pd.read_excel(uploaded_file)
                
                st.success(f"✅ Loaded {len(df):,} records!")
                st.dataframe(df.head(10), use_container_width=True)
                
                if st.button("💾 Save and Use This Data", type="primary"):
                    if "Customer" in data_type:
                        st.session_state.customer_data = df
                    else:
                        st.session_state.employee_data = df
                    st.success("✅ Data saved! Go to Predictions to analyze.")
                    st.balloons()
                    
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="glass-card">
                <div class="card-title">👥 Customer Data</div>
            </div>
            """, unsafe_allow_html=True)
            n_customers = st.slider("Number of customers", 100, 2000, 500)
            if st.button("Generate Customers", use_container_width=True):
                with st.spinner("Generating..."):
                    st.session_state.customer_data = generate_customer_data(n_customers)
                st.success(f"✅ Generated {n_customers} customers!")
                st.rerun()
        
        with col2:
            st.markdown("""
            <div class="glass-card">
                <div class="card-title">👔 Employee Data</div>
            </div>
            """, unsafe_allow_html=True)
            n_employees = st.slider("Number of employees", 50, 500, 200)
            if st.button("Generate Employees", use_container_width=True):
                with st.spinner("Generating..."):
                    st.session_state.employee_data = generate_employee_data(n_employees)
                st.success(f"✅ Generated {n_employees} employees!")
                st.rerun()


# ============== PREDICTIONS PAGE ==============
elif menu == "Predictions":
    st.markdown("""
    <div class="page-header">
        <div class="page-title">AI Predictions</div>
        <div class="page-subtitle">Machine learning powered risk analysis</div>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.customer_data is None and st.session_state.employee_data is None:
        st.warning("⚠️ No data loaded. Please upload or generate data first.")
    else:
        tab1, tab2 = st.tabs(["👥 Customer Churn", "👔 Employee Burnout"])
        
        with tab1:
            if st.session_state.customer_data is not None:
                st.markdown(f"""
                <div class="glass-card">
                    <div class="card-title">📊 Analyzing {len(st.session_state.customer_data):,} customers</div>
                </div>
                """, unsafe_allow_html=True)
                
                if 'churned' in st.session_state.customer_data.columns:
                    target_col = 'churned'
                else:
                    target_col = st.selectbox("Select target column:", st.session_state.customer_data.columns, key="cust_target")
                
                if st.button("🚀 Run Churn Prediction", type="primary", use_container_width=True):
                    with st.spinner("Training AI model..."):
                        predictor = st.session_state.customer_predictor
                        accuracy = predictor.train(st.session_state.customer_data, target_col)
                        results = predictor.predict(st.session_state.customer_data.drop(columns=[target_col]))
                        st.session_state.customer_data = results
                        st.session_state.predictions_made = True
                    
                    st.success(f"✅ Model accuracy: {accuracy*100:.1f}%")
                    
                    col1, col2, col3 = st.columns(3)
                    high = len(results[results['risk_level'] == 'High'])
                    med = len(results[results['risk_level'] == 'Medium'])
                    low = len(results[results['risk_level'] == 'Low'])
                    
                    col1.metric("🔴 High Risk", high)
                    col2.metric("🟡 Medium Risk", med)
                    col3.metric("🟢 Low Risk", low)
                    
                    st.subheader("🚨 High Risk Customers")
                    high_risk = results[results['risk_level'] == 'High'].sort_values('risk_score', ascending=False)
                    
                    # Dynamic column selection
                    display_cols = ['risk_score', 'risk_level']
                    for col in ['name', 'customer_id', 'days_since_last_purchase', 'email_open_rate', 'total_purchases']:
                        if col in high_risk.columns:
                            if col in ['name', 'customer_id']:
                                display_cols.insert(0, col)
                            else:
                                display_cols.append(col)
                    
                    st.dataframe(high_risk[display_cols].head(10), use_container_width=True)
                    
                    st.subheader("📈 Feature Importance")
                    importance = predictor.get_feature_importance()
                    fig = px.bar(importance.head(10), x='importance', y='feature', orientation='h',
                                 color='importance', color_continuous_scale='Purples')
                    fig.update_layout(
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font_color='rgba(255,255,255,0.8)',
                        yaxis={'categoryorder':'total ascending'},
                        xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                        margin=dict(t=20, b=20, l=20, r=20),
                        coloraxis_showscale=False
                    )
                    st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("👥 No customer data loaded. Go to Upload Data to add some.")
        
        with tab2:
            if st.session_state.employee_data is not None:
                st.markdown(f"""
                <div class="glass-card">
                    <div class="card-title">📊 Analyzing {len(st.session_state.employee_data):,} employees</div>
                </div>
                """, unsafe_allow_html=True)
                
                if 'burned_out' in st.session_state.employee_data.columns:
                    target_col = 'burned_out'
                else:
                    target_col = st.selectbox("Select target column:", st.session_state.employee_data.columns, key="emp_target")
                
                if st.button("🚀 Run Burnout Prediction", type="primary", use_container_width=True):
                    with st.spinner("Training AI model..."):
                        predictor = st.session_state.employee_predictor
                        accuracy = predictor.train(st.session_state.employee_data, target_col)
                        results = predictor.predict(st.session_state.employee_data.drop(columns=[target_col]))
                        st.session_state.employee_data = results
                        st.session_state.predictions_made = True
                    
                    st.success(f"✅ Model accuracy: {accuracy*100:.1f}%")
                    
                    col1, col2, col3 = st.columns(3)
                    high = len(results[results['risk_level'] == 'High'])
                    med = len(results[results['risk_level'] == 'Medium'])
                    low = len(results[results['risk_level'] == 'Low'])
                    
                    col1.metric("🔴 High Risk", high)
                    col2.metric("🟡 Medium Risk", med)
                    col3.metric("🟢 Low Risk", low)
                    
                    st.subheader("🚨 High Risk Employees")
                    high_risk = results[results['risk_level'] == 'High'].sort_values('risk_score', ascending=False)
                    
                    # Dynamic column selection
                    display_cols = ['risk_score', 'risk_level']
                    for col in ['name', 'employee_id', 'department', 'avg_hours_per_week', 'late_nights_last_month']:
                        if col in high_risk.columns:
                            if col in ['name', 'employee_id']:
                                display_cols.insert(0, col)
                            else:
                                display_cols.append(col)
                    
                    st.dataframe(high_risk[display_cols].head(10), use_container_width=True)
                    
                    st.subheader("📈 Feature Importance")
                    importance = predictor.get_feature_importance()
                    fig = px.bar(importance.head(10), x='importance', y='feature', orientation='h',
                                 color='importance', color_continuous_scale='Oranges')
                    fig.update_layout(
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font_color='rgba(255,255,255,0.8)',
                        yaxis={'categoryorder':'total ascending'},
                        xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                        margin=dict(t=20, b=20, l=20, r=20),
                        coloraxis_showscale=False
                    )
                    st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("👔 No employee data loaded. Go to Upload Data to add some.")


# ============== ANALYTICS PAGE ==============
elif menu == "Analytics":
    st.markdown("""
    <div class="page-header">
        <div class="page-title">Analytics</div>
        <div class="page-subtitle">Deep dive into your data patterns</div>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.customer_data is None and st.session_state.employee_data is None:
        st.warning("⚠️ No data loaded. Please upload or generate data first.")
    else:
        data_choice = st.radio("Select data:", ["👥 Customers", "👔 Employees"], horizontal=True)
        
        if "Customer" in data_choice:
            df = st.session_state.customer_data
        else:
            df = st.session_state.employee_data
        
        if df is not None:
            numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
            
            if len(numeric_cols) == 0:
                st.warning("No numeric columns found for analysis.")
            else:
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown('<div class="glass-card"><div class="card-title">📈 Distribution</div></div>', unsafe_allow_html=True)
                    selected_col = st.selectbox("Column:", numeric_cols)
                    fig = px.histogram(df, x=selected_col, nbins=30, color_discrete_sequence=['#667eea'])
                    fig.update_layout(
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font_color='rgba(255,255,255,0.8)',
                        xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                        yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    st.markdown('<div class="glass-card"><div class="card-title">🔗 Correlation Heatmap</div></div>', unsafe_allow_html=True)
                    
                    # Select only numeric columns for correlation
                    corr_cols = [c for c in numeric_cols if c not in ['prediction']][:10]  # Limit to 10 columns
                    if len(corr_cols) >= 2:
                        corr = df[corr_cols].corr()
                        fig = px.imshow(corr, color_continuous_scale='RdBu_r', text_auto='.2f',
                                        aspect='auto')
                        fig.update_layout(
                            paper_bgcolor='rgba(0,0,0,0)',
                            font_color='rgba(255,255,255,0.8)',
                            margin=dict(t=20, b=20, l=20, r=20)
                        )
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("Need at least 2 numeric columns for correlation analysis.")
                
                # Scatter plot
                st.markdown('<div class="glass-card"><div class="card-title">📊 Scatter Analysis</div></div>', unsafe_allow_html=True)
                col1, col2 = st.columns(2)
                with col1:
                    x_col = st.selectbox("X-axis:", numeric_cols, key="scatter_x")
                with col2:
                    y_col = st.selectbox("Y-axis:", numeric_cols, index=min(1, len(numeric_cols)-1), key="scatter_y")
                
                color_col = None
                if 'risk_level' in df.columns:
                    color_col = 'risk_level'
                
                fig = px.scatter(df, x=x_col, y=y_col, color=color_col,
                                 color_discrete_map={'High':'#ff6b6b', 'Medium':'#ffa502', 'Low':'#2ed573'})
                fig.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font_color='rgba(255,255,255,0.8)',
                    xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                    yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
                )
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data available for selected category.")


# ============== ACTIONS PAGE ==============
elif menu == "Actions":
    st.markdown("""
    <div class="page-header">
        <div class="page-title">Smart Actions</div>
        <div class="page-subtitle">AI-recommended retention strategies</div>
    </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.predictions_made:
        st.warning("⚠️ Run predictions first to see recommended actions.")
        st.info("Go to the Predictions tab and run predictions on your data.")
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="glass-card"><div class="card-title">👥 Customer Actions</div></div>', unsafe_allow_html=True)
            
            if st.session_state.customer_data is not None and 'risk_level' in st.session_state.customer_data.columns:
                high_risk = st.session_state.customer_data[st.session_state.customer_data['risk_level'] == 'High']
                
                if len(high_risk) > 0:
                    # Get name column
                    name_col = 'name' if 'name' in high_risk.columns else 'customer_id'
                    selected = st.selectbox("Select customer:", high_risk[name_col].tolist(), key="cust_select")
                    row = high_risk[high_risk[name_col] == selected].iloc[0]
                    
                    st.markdown(f"""
                    <div class="alert-item high">
                        <div class="alert-content">
                            <div class="alert-name">{selected}</div>
                            <div class="alert-reason">Risk Score: {row['risk_score']:.0f}%</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.write("**Recommended Actions:**")
                    for action in st.session_state.customer_predictor.get_actions('High'):
                        st.checkbox(action, key=f"c_{action}")
                    
                    if st.button("✅ Execute Actions", key="exec_c", use_container_width=True):
                        st.success("✅ Actions queued for execution!")
                        st.balloons()
                else:
                    st.success("🎉 No high-risk customers!")
            else:
                st.info("Run customer predictions first.")
        
        with col2:
            st.markdown('<div class="glass-card"><div class="card-title">👔 Employee Actions</div></div>', unsafe_allow_html=True)
            
            if st.session_state.employee_data is not None and 'risk_level' in st.session_state.employee_data.columns:
                high_risk = st.session_state.employee_data[st.session_state.employee_data['risk_level'] == 'High']
                
                if len(high_risk) > 0:
                    name_col = 'name' if 'name' in high_risk.columns else 'employee_id'
                    selected = st.selectbox("Select employee:", high_risk[name_col].tolist(), key="emp_select")
                    row = high_risk[high_risk[name_col] == selected].iloc[0]
                    
                    dept = row.get('department', 'N/A')
                    st.markdown(f"""
                    <div class="alert-item high">
                        <div class="alert-content">
                            <div class="alert-name">{selected}</div>
                            <div class="alert-reason">Department: {dept} • Risk Score: {row['risk_score']:.0f}%</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.write("**Recommended Actions:**")
                    for action in st.session_state.employee_predictor.get_actions('High'):
                        st.checkbox(action, key=f"e_{action}")
                    
                    if st.button("✅ Execute Actions", key="exec_e", use_container_width=True):
                        st.success("✅ Actions queued for execution!")
                        st.balloons()
                else:
                    st.success("🎉 No high-risk employees!")
            else:
                st.info("Run employee predictions first.")


# ============== SETTINGS PAGE ==============
elif menu == "Settings":
    st.markdown("""
    <div class="page-header">
        <div class="page-title">Settings</div>
        <div class="page-subtitle">Configure your SENTINEL instance</div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="glass-card"><div class="card-title">🎚️ Risk Thresholds</div></div>', unsafe_allow_html=True)
        high_thresh = st.slider("High Risk Threshold (%)", 0, 100, 70)
        med_thresh = st.slider("Medium Risk Threshold (%)", 0, 100, 40)
        
        st.markdown('<div class="glass-card"><div class="card-title">🔔 Notifications</div></div>', unsafe_allow_html=True)
        st.toggle("Email notifications", value=True)
        st.toggle("SMS notifications", value=False)
        st.toggle("Slack integration", value=False)
    
    with col2:
        st.markdown('<div class="glass-card"><div class="card-title">🤖 Model Settings</div></div>', unsafe_allow_html=True)
        model_choice = st.selectbox("Prediction Model", ["XGBoost", "Random Forest", "Logistic Regression"])
        retrain = st.selectbox("Auto-retrain frequency", ["Daily", "Weekly", "Monthly", "Manual only"])
        
        st.markdown('<div class="glass-card"><div class="card-title">💾 Data Management</div></div>', unsafe_allow_html=True)
        
        if st.button("🗑️ Clear All Data", use_container_width=True):
            st.session_state.customer_data = None
            st.session_state.employee_data = None
            st.session_state.predictions_made = False
            st.success("✅ All data cleared!")
            st.rerun()
        
        if st.button("📥 Export Results", use_container_width=True):
            if st.session_state.customer_data is not None and 'risk_score' in st.session_state.customer_data.columns:
                csv = st.session_state.customer_data.to_csv(index=False)
                st.download_button(
                    label="📥 Download Customer Results",
                    data=csv,
                    file_name="sentinel_customer_predictions.csv",
                    mime="text/csv"
                )
            if st.session_state.employee_data is not None and 'risk_score' in st.session_state.employee_data.columns:
                csv = st.session_state.employee_data.to_csv(index=False)
                st.download_button(
                    label="📥 Download Employee Results",
                    data=csv,
                    file_name="sentinel_employee_predictions.csv",
                    mime="text/csv"
                )
            if not st.session_state.predictions_made:
                st.info("Run predictions first to export results.")


# Footer
st.markdown("""
<div style="text-align: center; padding: 2rem; color: rgba(255,255,255,0.4); font-size: 0.85rem; margin-top: 2rem; border-top: 1px solid rgba(255,255,255,0.1);">
    🛡️ SENTINEL v1.0 | Built by Prince Ochidi | Powered by XGBoost + Streamlit
</div>
""", unsafe_allow_html=True)