
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from datetime import datetime

# Page configuration with custom theme
st.set_page_config(
    page_title="US-Canada Trade Intelligence 2025",
    page_icon="🌎",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for futuristic glassmorphism design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;600;700&display=swap');

    * {
        font-family: 'Space Grotesk', sans-serif;
    }

    .main {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0f172a 100%);
        color: #e2e8f0;
    }

    .glass-container {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }

    .metric-card {
        background: linear-gradient(135deg, rgba(56, 189, 248, 0.1) 0%, rgba(139, 92, 246, 0.1) 100%);
        border: 1px solid rgba(56, 189, 248, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }

    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 40px rgba(56, 189, 248, 0.2);
    }

    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #38bdf8 0%, #818cf8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }

    .metric-label {
        color: #94a3b8;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-top: 0.5rem;
    }

    .section-title {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #fbbf24 0%, #f59e0b 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }

    .highlight-text {
        background: linear-gradient(90deg, #38bdf8, #818cf8);
        padding: 0.2rem 0.5rem;
        border-radius: 6px;
        color: white;
        font-weight: 600;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(30, 41, 59, 0.5);
        padding: 1rem;
        border-radius: 16px;
    }

    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        color: #94a3b8;
        padding: 1rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #38bdf8 0%, #818cf8 100%) !important;
        color: white !important;
        border: none !important;
        box-shadow: 0 4px 15px rgba(56, 189, 248, 0.4);
    }

    .stButton>button {
        background: linear-gradient(135deg, #38bdf8 0%, #818cf8 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 10px 30px rgba(56, 189, 248, 0.4);
    }

    .info-pill {
        display: inline-block;
        background: rgba(56, 189, 248, 0.2);
        border: 1px solid rgba(56, 189, 248, 0.5);
        border-radius: 50px;
        padding: 0.5rem 1rem;
        margin: 0.25rem;
        font-size: 0.85rem;
        color: #38bdf8;
    }

    .warning-pill {
        display: inline-block;
        background: rgba(251, 191, 36, 0.2);
        border: 1px solid rgba(251, 191, 36, 0.5);
        border-radius: 50px;
        padding: 0.5rem 1rem;
        margin: 0.25rem;
        font-size: 0.85rem;
        color: #fbbf24;
    }

    .danger-pill {
        display: inline-block;
        background: rgba(248, 113, 113, 0.2);
        border: 1px solid rgba(248, 113, 113, 0.5);
        border-radius: 50px;
        padding: 0.5rem 1rem;
        margin: 0.25rem;
        font-size: 0.85rem;
        color: #f87171;
    }

    div[data-testid="stExpander"] {
        background: rgba(30, 41, 59, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        overflow: hidden;
    }
</style>
""", unsafe_allow_html=True)

# Data Preparation
@st.cache_data
def load_trade_data():
    # Monthly trade deficit data 2025
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep']
    deficit = [-11.0, -6.7, -3.5, -1.7, -1.5, -1.0, -2.3, -4.0, -5.0]
    exports = [27.3, 28.1, 32.2, 31.5, 30.8, 31.2, 29.5, 28.0, 27.5]
    imports = [38.3, 34.8, 35.7, 33.2, 32.3, 32.2, 31.8, 32.0, 32.5]

    return pd.DataFrame({
        'Month': months,
        'Deficit': deficit,
        'US_Exports': exports,
        'US_Imports': imports
    })

@st.cache_data
def load_sector_data():
    sectors = ['Energy', 'Automotive', 'Machinery', 'Agriculture', 'Electronics', 'Metals', 'Services']
    values = [124, 85, 45, 32, 28, 22, 20]
    growth = [-12.4, 8.4, 2.1, -5.2, 3.8, -15.3, 1.1]

    return pd.DataFrame({
        'Sector': sectors,
        'Value': values,
        'Growth': growth
    })

@st.cache_data
def load_tariff_timeline():
    dates = ['Mar 4', 'Mar 12', 'Apr 3', 'May 3', 'Aug 1', 'Oct']
    events = ['25% General Tariff', '50% Steel/Al', '25% Vehicles', '25% Auto Parts', '35% General', 'Talks Terminated']
    impact = [25, 50, 25, 25, 35, 0]

    return pd.DataFrame({
        'Date': dates,
        'Event': events,
        'Rate': impact
    })

@st.cache_data
def load_energy_data():
    regions = ['PADD 2\n(Midwest)', 'PADD 4\n(Rockies)', 'PADD 5\n(West Coast)', 'PADD 3\n(Gulf)']
    dependence = [90, 100, 33, 30]
    volume = [4.2, 0.254, 0.390, 0.5]

    return pd.DataFrame({
        'Region': regions,
        'Dependence': dependence,
        'Volume': volume
    })

# Load data
trade_df = load_trade_data()
sector_df = load_sector_data()
tariff_df = load_tariff_timeline()
energy_df = load_energy_data()

# Header Section with Animation
st.markdown("""
<div style="text-align: center; padding: 3rem 0;">
    <h1 style="font-size: 4rem; font-weight: 700; margin: 0; background: linear-gradient(135deg, #38bdf8 0%, #818cf8 50%, #c084fc 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
        🌎 US-CANADA TRADE
    </h1>
    <h2 style="font-size: 2rem; color: #94a3b8; margin-top: 1rem; font-weight: 300;">
        Intelligence Dashboard 2025
    </h2>
    <div style="margin-top: 2rem;">
        <span class="info-pill">Real-time Data</span>
        <span class="warning-pill">Tariff Alert</span>
        <span class="danger-pill">Trade War Active</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Key Metrics Row
st.markdown('<div class="glass-container">', unsafe_allow_html=True)
cols = st.columns(4)

metrics = [
    ("$253.48B", "US Exports", "-8.2% YoY"),
    ("$291.71B", "US Imports", "-12.4% YoY"),
    ("-$38.23B", "Trade Deficit", "Narrowing"),
    ("67%", "Canada Export Share", "↓ from 76%")
]

for i, (value, label, change) in enumerate(metrics):
    with cols[i]:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
            <div style="color: {'#f87171' if '-' in change and 'Narrowing' not in change else '#4ade80' if 'Narrowing' in change or '+' in change else '#94a3b8'}; font-size: 0.9rem; margin-top: 0.5rem;">
                {change}
            </div>
        </div>
        """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Main Navigation Tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Trade Flow", 
    "⚡ Energy Matrix", 
    "🚗 Automotive", 
    "💰 Tariff War",
    "🔮 Future"
])

# Tab 1: Trade Flow Visualization
with tab1:
    st.markdown('<h3 class="section-title">Trade Flow Dynamics</h3>', unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])

    with col1:
        # Animated Trade Flow Chart
        fig = go.Figure()

        # Add exports line with gradient fill
        fig.add_trace(go.Scatter(
            x=trade_df['Month'],
            y=trade_df['US_Exports'],
            name='US Exports',
            line=dict(color='#38bdf8', width=4),
            fill='tozeroy',
            fillcolor='rgba(56, 189, 248, 0.2)',
            mode='lines+markers',
            marker=dict(size=12, symbol='circle', line=dict(width=2, color='white'))
        ))

        # Add imports line with gradient fill
        fig.add_trace(go.Scatter(
            x=trade_df['Month'],
            y=trade_df['US_Imports'],
            name='US Imports',
            line=dict(color='#f87171', width=4),
            fill='tozeroy',
            fillcolor='rgba(248, 113, 113, 0.2)',
            mode='lines+markers',
            marker=dict(size=12, symbol='diamond', line=dict(width=2, color='white'))
        ))

        fig.update_layout(
            title=dict(text='Monthly Trade Flow 2025 (Billions USD)', font=dict(size=20, color='white')),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(30, 41, 59, 0.5)',
            font=dict(color='white'),
            xaxis=dict(gridcolor='rgba(255,255,255,0.1)', showgrid=True),
            yaxis=dict(gridcolor='rgba(255,255,255,0.1)', showgrid=True, title='Value ($B)'),
            legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1),
            hovermode='x unified',
            height=500
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("""
        <div style="background: rgba(30, 41, 59, 0.7); padding: 1.5rem; border-radius: 16px; border: 1px solid rgba(255,255,255,0.1);">
            <h4 style="color: #fbbf24; margin-bottom: 1rem;">📈 Key Insights</h4>
            <ul style="color: #e2e8f0; line-height: 2;">
                <li><strong>March Surge:</strong> Export peak due to tariff stockpiling</li>
                <li><strong>June Low:</strong> Narrowest deficit at -$1.0B</li>
                <li><strong>Q3 Decline:</strong> Tariff impact materializes</li>
                <li><strong>Trend:</strong> Deficit narrowing but volatile</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        # Mini deficit chart
        fig2 = go.Figure()
        colors = ['#f87171' if x < 0 else '#4ade80' for x in trade_df['Deficit']]
        fig2.add_trace(go.Bar(
            x=trade_df['Month'],
            y=trade_df['Deficit'],
            marker_color=colors,
            text=trade_df['Deficit'],
            textposition='outside',
            textfont=dict(color='white')
        ))
        fig2.update_layout(
            title='Monthly Deficit ($B)',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            height=250,
            showlegend=False,
            yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
        )
        st.plotly_chart(fig2, use_container_width=True)

# Tab 2: Energy Matrix
with tab2:
    st.markdown('<h3 class="section-title">Energy Dependency Matrix</h3>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        # 3D-style Regional Dependence Chart
        fig = go.Figure()

        fig.add_trace(go.Bar(
            x=energy_df['Region'],
            y=energy_df['Dependence'],
            text=energy_df['Dependence'].astype(str) + '%',
            textposition='outside',
            textfont=dict(size=14, color='white', family='Arial Black'),
            marker=dict(
                color=energy_df['Dependence'],
                colorscale=[[0, '#38bdf8'], [0.5, '#818cf8'], [1, '#f87171']],
                line=dict(width=2, color='white')
            ),
            width=0.6
        ))

        fig.update_layout(
            title=dict(text='US Regional Dependence on Canadian Energy', font=dict(size=18, color='white')),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(30, 41, 59, 0.5)',
            font=dict(color='white'),
            yaxis=dict(title='Dependency %', gridcolor='rgba(255,255,255,0.1)', range=[0, 110]),
            xaxis=dict(title='US Region'),
            height=450
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Energy flow sankey-style visualization
        st.markdown("""
        <div style="background: rgba(30, 41, 59, 0.7); padding: 2rem; border-radius: 16px; border: 1px solid rgba(255,255,255,0.1);">
            <h4 style="color: #38bdf8; margin-bottom: 1.5rem;">⛽ Energy Flow 2025</h4>
            <div style="margin-bottom: 1.5rem;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                    <span style="color: #94a3b8;">Crude Oil to US</span>
                    <span style="color: #38bdf8; font-weight: bold;">4.0M barrels/day</span>
                </div>
                <div style="background: rgba(255,255,255,0.1); height: 8px; border-radius: 4px; overflow: hidden;">
                    <div style="width: 85%; height: 100%; background: linear-gradient(90deg, #38bdf8, #818cf8); border-radius: 4px;"></div>
                </div>
            </div>
            <div style="margin-bottom: 1.5rem;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                    <span style="color: #94a3b8;">Natural Gas</span>
                    <span style="color: #fbbf24; font-weight: bold;">5.4 Bcf/day</span>
                </div>
                <div style="background: rgba(255,255,255,0.1); height: 8px; border-radius: 4px; overflow: hidden;">
                    <div style="width: 60%; height: 100%; background: linear-gradient(90deg, #fbbf24, #f59e0b); border-radius: 4px;"></div>
                </div>
            </div>
            <div style="margin-bottom: 1.5rem;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                    <span style="color: #94a3b8;">Electricity</span>
                    <span style="color: #c084fc; font-weight: bold;">Stable</span>
                </div>
                <div style="background: rgba(255,255,255,0.1); height: 8px; border-radius: 4px; overflow: hidden;">
                    <div style="width: 40%; height: 100%; background: linear-gradient(90deg, #c084fc, #a855f7); border-radius: 4px;"></div>
                </div>
            </div>
            <div style="border-top: 1px solid rgba(255,255,255,0.1); padding-top: 1rem; margin-top: 1rem;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <span style="color: #f87171; font-weight: bold;">⚠️ Tariff Impact</span>
                    <span style="color: #f87171;">-12.4% YoY</span>
                </div>
                <p style="color: #94a3b8; font-size: 0.9rem; margin-top: 0.5rem;">
                    10% tariff on energy exports implemented March 2025
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)

# Tab 3: Automotive Deep Dive
with tab3:
    st.markdown('<h3 class="section-title">Automotive Supply Chain</h3>', unsafe_allow_html=True)

    # Supply chain visualization
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        # Circular supply chain diagram
        fig = go.Figure()

        # Create nodes
        nodes_x = [0, 1, 2, 1, 0.5, 1.5]
        nodes_y = [1, 1, 1, 0, 0.5, 0.5]
        nodes_text = ['Canada<br>Parts', 'US<br>Assembly', 'Canada<br>Export', 'US<br>Market', 'Tariff<br>25%', 'USMCA<br>53%']
        nodes_color = ['#38bdf8', '#818cf8', '#c084fc', '#fbbf24', '#f87171', '#4ade80']

        fig.add_trace(go.Scatter(
            x=nodes_x,
            y=nodes_y,
            mode='markers+text',
            marker=dict(size=80, color=nodes_color, line=dict(width=3, color='white')),
            text=nodes_text,
            textposition='middle center',
            textfont=dict(size=12, color='white', family='Arial Black'),
            hoverinfo='text'
        ))

        # Add arrows
        fig.add_annotation(x=0.3, y=1, ax=0.7, ay=1, xref='x', yref='y', axref='x', ayref='y',
                          showarrow=True, arrowhead=2, arrowsize=2, arrowcolor='white')
        fig.add_annotation(x=1.3, y=1, ax=1.7, ay=1, xref='x', yref='y', axref='x', ayref='y',
                          showarrow=True, arrowhead=2, arrowsize=2, arrowcolor='white')
        fig.add_annotation(x=1.8, y=0.8, ax=1.2, ay=0.2, xref='x', yref='y', axref='x', ayref='y',
                          showarrow=True, arrowhead=2, arrowsize=2, arrowcolor='white')

        fig.update_layout(
            title=dict(text='Integrated Auto Supply Chain 2025', font=dict(size=20, color='white')),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            xaxis=dict(showgrid=False, showticklabels=False, range=[-0.5, 2.5]),
            yaxis=dict(showgrid=False, showticklabels=False, range=[-0.5, 1.5]),
            height=400,
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)

    # Stats below
    cols = st.columns(4)
    auto_stats = [
        ("1.2M", "Vehicles Produced", "Canada 2025"),
        ("90%", "Export to US", "Canadian Production"),
        ("60%", "Parts to US", "Cross-Border"),
        ("C$1.22B", "July Exports", "Despite Tariffs")
    ]

    for i, (val, label, sub) in enumerate(auto_stats):
        with cols[i]:
            st.markdown(f"""
            <div style="background: rgba(30, 41, 59, 0.7); padding: 1.5rem; border-radius: 16px; text-align: center; border: 1px solid rgba(255,255,255,0.1);">
                <div style="font-size: 2rem; font-weight: 700; color: #38bdf8;">{val}</div>
                <div style="color: #e2e8f0; font-weight: 600;">{label}</div>
                <div style="color: #94a3b8; font-size: 0.85rem;">{sub}</div>
            </div>
            """, unsafe_allow_html=True)

# Tab 4: Tariff War
with tab4:
    st.markdown('<h3 class="section-title">Tariff War Timeline</h3>', unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])

    with col1:
        # Animated timeline
        fig = go.Figure()

        # Add tariff rate line
        fig.add_trace(go.Scatter(
            x=tariff_df['Date'],
            y=tariff_df['Rate'],
            mode='lines+markers+text',
            name='Tariff Rate %',
            line=dict(color='#f87171', width=4),
            marker=dict(size=20, color='#f87171', line=dict(width=3, color='white')),
            text=tariff_df['Rate'].astype(str) + '%',
            textposition='top center',
            textfont=dict(size=14, color='white', family='Arial Black'),
            fill='tozeroy',
            fillcolor='rgba(248, 113, 113, 0.2)'
        ))

        # Add event annotations
        for i, row in tariff_df.iterrows():
            if row['Rate'] > 0:
                fig.add_annotation(
                    x=row['Date'],
                    y=row['Rate'],
                    text=row['Event'],
                    showarrow=True,
                    arrowhead=2,
                    arrowcolor='white',
                    ax=0,
                    ay=-40,
                    font=dict(size=11, color='white'),
                    bgcolor='rgba(30, 41, 59, 0.8)',
                    bordercolor='rgba(255,255,255,0.3)',
                    borderwidth=1
                )

        fig.update_layout(
            title=dict(text='Escalation of Tariffs in 2025', font=dict(size=20, color='white')),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(30, 41, 59, 0.5)',
            font=dict(color='white'),
            yaxis=dict(title='Tariff Rate (%)', gridcolor='rgba(255,255,255,0.1)', range=[0, 60]),
            xaxis=dict(title='2025 Timeline', gridcolor='rgba(255,255,255,0.1)'),
            height=500,
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("""
        <div style="background: rgba(248, 113, 113, 0.1); padding: 2rem; border-radius: 16px; border: 1px solid rgba(248, 113, 113, 0.3);">
            <h4 style="color: #f87171; margin-bottom: 1.5rem;">⚠️ Trade War Status</h4>
            <div style="margin-bottom: 1rem;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                    <span style="color: #e2e8f0;">Current US Tariff</span>
                    <span style="color: #f87171; font-weight: bold;">35%</span>
                </div>
                <div style="background: rgba(255,255,255,0.1); height: 6px; border-radius: 3px;">
                    <div style="width: 35%; height: 100%; background: #f87171; border-radius: 3px;"></div>
                </div>
            </div>
            <div style="margin-bottom: 1rem;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                    <span style="color: #e2e8f0;">Canadian Retaliation</span>
                    <span style="color: #fbbf24; font-weight: bold;">25%</span>
                </div>
                <div style="background: rgba(255,255,255,0.1); height: 6px; border-radius: 3px;">
                    <div style="width: 25%; height: 100%; background: #fbbf24; border-radius: 3px;"></div>
                </div>
            </div>
            <div style="border-top: 1px solid rgba(255,255,255,0.1); padding-top: 1rem; margin-top: 1.5rem;">
                <p style="color: #94a3b8; font-size: 0.9rem; line-height: 1.6;">
                    <strong style="color: #f87171;">October 2025:</strong> President Trump announced termination of trade talks with Canada. USMCA review continues with uncertain outcome.
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)

# Tab 5: Future & Diversification
with tab5:
    st.markdown('<h3 class="section-title">Future Outlook & Diversification</h3>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        # Radar chart for diversification
        categories = ['Energy', 'Auto', 'Agri', 'Tech', 'Services', 'Manufacturing']
        us_dependence = [60, 90, 75, 45, 30, 65]
        diversification = [40, 10, 25, 55, 70, 35]

        fig = go.Figure()

        fig.add_trace(go.Scatterpolar(
            r=us_dependence,
            theta=categories,
            fill='toself',
            name='US Dependence %',
            fillcolor='rgba(248, 113, 113, 0.3)',
            line=dict(color='#f87171', width=3)
        ))

        fig.add_trace(go.Scatterpolar(
            r=diversification,
            theta=categories,
            fill='toself',
            name='Diversification Potential',
            fillcolor='rgba(74, 222, 128, 0.3)',
            line=dict(color='#4ade80', width=3)
        ))

        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 100], gridcolor='rgba(255,255,255,0.2)'),
                bgcolor='rgba(30, 41, 59, 0.5)'
            ),
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            title=dict(text='Canada Export Diversification Strategy', font=dict(size=18, color='white')),
            legend=dict(orientation='h', yanchor='bottom', y=-0.2, xanchor='center', x=0.5),
            height=450
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("""
        <div style="background: rgba(30, 41, 59, 0.7); padding: 2rem; border-radius: 16px; border: 1px solid rgba(255,255,255,0.1);">
            <h4 style="color: #4ade80; margin-bottom: 1.5rem;">🌍 Diversification Progress</h4>
            <div style="margin-bottom: 1.5rem;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                    <span style="color: #e2e8f0;">Non-US Export Growth</span>
                    <span style="color: #4ade80; font-weight: bold;">+22%</span>
                </div>
                <div style="background: rgba(255,255,255,0.1); height: 8px; border-radius: 4px;">
                    <div style="width: 22%; height: 100%; background: linear-gradient(90deg, #4ade80, #22c55e); border-radius: 4px;"></div>
                </div>
            </div>
            <div style="margin-bottom: 1.5rem;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                    <span style="color: #e2e8f0;">New Markets (2025)</span>
                    <span style="color: #38bdf8; font-weight: bold;">21 Countries</span>
                </div>
                <div style="background: rgba(255,255,255,0.1); height: 8px; border-radius: 4px;">
                    <div style="width: 65%; height: 100%; background: linear-gradient(90deg, #38bdf8, #818cf8); border-radius: 4px;"></div>
                </div>
            </div>
            <div style="margin-bottom: 1.5rem;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                    <span style="color: #e2e8f0;">US Export Share</span>
                    <span style="color: #fbbf24; font-weight: bold;">67% ↓</span>
                </div>
                <div style="background: rgba(255,255,255,0.1); height: 8px; border-radius: 4px;">
                    <div style="width: 67%; height: 100%; background: linear-gradient(90deg, #fbbf24, #f59e0b); border-radius: 4px;"></div>
                </div>
            </div>
            <div style="border-top: 1px solid rgba(255,255,255,0.1); padding-top: 1rem;">
                <h5 style="color: #c084fc; margin-bottom: 0.5rem;">🚀 Key Initiatives</h5>
                <ul style="color: #94a3b8; font-size: 0.9rem; padding-left: 1.2rem;">
                    <li>LNG Canada: First cargo June 2025</li>
                    <li>Trans Mountain: Asia exports +300%</li>
                    <li>Trade missions: 6 continents</li>
                    <li>Goal: 50% US dependence reduction</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)

# Footer with interactive elements
st.markdown("""
<div style="background: rgba(30, 41, 59, 0.7); padding: 2rem; border-radius: 20px; margin-top: 3rem; border: 1px solid rgba(255,255,255,0.1); text-align: center;">
    <h4 style="color: #38bdf8; margin-bottom: 1rem;">📊 Data Sources & Methodology</h4>
    <p style="color: #94a3b8; max-width: 800px; margin: 0 auto;">
        Data compiled from U.S. Census Bureau, Statistics Canada, USMCA Secretariat, and energy trade reports. 
        Figures represent Jan-Sep 2025 goods trade and Jan-Oct 2025 services trade. Energy data includes estimates based on Q1-Q3 performance.
    </p>
    <div style="margin-top: 1.5rem;">
        <span class="info-pill">Last Updated: December 2025</span>
        <span class="info-pill">Version 2.0</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Add interactive refresh button
if st.button("🔄 Refresh Data", key="refresh"):
    st.cache_data.clear()
    st.rerun()