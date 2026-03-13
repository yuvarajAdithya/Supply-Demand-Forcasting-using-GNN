import streamlit as st
import pandas as pd
import os
from datetime import timedelta
import numpy as np
import networkx as nx
import plotly.graph_objects as go
import plotly.express as px
template = "plotly_white"

# ------------------------------
# Page Config
# ------------------------------
st.set_page_config(page_title="Advanced Supply Chain Dashboard", layout="wide")
st.sidebar.title("Navigate Sections")

# ------------------------------
# Project-relative paths (works locally and on Streamlit Cloud)
# ------------------------------
from pathlib import Path

# Get the repository root (one level up from streamlit_app)
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Use correct capitalization as in the repository
NODES_PATH = PROJECT_ROOT / "Raw Dataset" / "Nodes" / "Nodes.csv"
EDGES_PATH = PROJECT_ROOT / "Raw Dataset" / "Edges" / "Edges (Plant).csv"
TIME_SERIES_PATH = PROJECT_ROOT / "Raw Dataset" / "Temporal Data" / "Unit" / "Delivery To distributor.csv"

# Convert Path objects to strings for pandas
NODES_PATH = str(NODES_PATH)
EDGES_PATH = str(EDGES_PATH)
TIME_SERIES_PATH = str(TIME_SERIES_PATH)

# ------------------------------
# Load Files
# ------------------------------
def load_csv(path, parse_dates=None):
    try:
        return pd.read_csv(path, parse_dates=parse_dates)
    except:
        return pd.DataFrame()

nodes_df = load_csv(NODES_PATH)
edges_df = load_csv(EDGES_PATH)
ts_df = load_csv(TIME_SERIES_PATH, parse_dates=["Date"])

# ------------------------------
# Sidebar Menu
# ------------------------------
menu_options = [
    "Dashboard Overview",
    "Node Distribution",
    "Delivery Trends",
    "Predicted Delivery",
    "Supply Chain Network",
    "Edges per Plant"
]
choice = st.sidebar.selectbox("Select Section", menu_options)

# ------------------------------
# 1️⃣ Dashboard Overview (Enhanced)
# ------------------------------
if choice == "Dashboard Overview":
    st.title("📊 Executive Supply Chain Overview")

    # Check data availability
    if nodes_df.empty or edges_df.empty or ts_df.empty:
        st.warning("One or more datasets (nodes, edges, timeseries) are missing or empty.")
    else:
        # KPI cards
        total_nodes = len(nodes_df)
        total_edges = len(edges_df)
        total_records = len(ts_df)
        date_range = f"{ts_df['Date'].min().date()} to {ts_df['Date'].max().date()}"

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Total Nodes", total_nodes)
        k2.metric("Total Edges", total_edges)
        k3.metric("Timeseries Records", total_records)
        k4.metric("Date Range", date_range)

        st.markdown("---")

        # Data health gauges
        missing_nodes = nodes_df.isnull().mean().mean() * 100
        missing_edges = edges_df.isnull().mean().mean() * 100
        missing_ts = ts_df.isnull().mean().mean() * 100

        h1, h2, h3 = st.columns(3)
        h1.progress(100 - int(missing_nodes), text="Nodes Data Health")
        h2.progress(100 - int(missing_edges), text="Edges Data Health")
        h3.progress(100 - int(missing_ts), text="Timeseries Health")

        st.markdown("### Recent Data Snapshot")
        # Show last 5 rows of time series for quick glance
        preview = ts_df.sort_values("Date", ascending=False).head(5)
        st.dataframe(preview.set_index("Date"))

        st.markdown("### Recent Demand Trend (Sparkline)")
        # Sparkline of total daily deliveries
        daily_total = ts_df.groupby("Date").sum(numeric_only=True).sum(axis=1).reset_index(name="Total")
        fig_spark = px.line(
            daily_total.tail(30),
            x="Date",
            y="Total",
            title="Last 30 Days Total Deliveries",
            template=template,
            height=200
        )
        fig_spark.update_traces(line=dict(color="green", width=2))
        fig_spark.update_layout(margin=dict(t=30, b=0, l=0, r=0), xaxis_title=None, yaxis_title=None)
        st.plotly_chart(fig_spark, use_container_width=True)


# ------------------------------
# 2️⃣ Node Distribution (Enhanced)
# ------------------------------
elif choice == "Node Distribution":
    st.title("Node Distribution Overview")
    
    if nodes_df.empty or 'Node' not in nodes_df.columns:
        st.warning("Node data not available or missing 'Node' column.")
    else:
        # Count occurrences
        node_counts = (
            nodes_df['Node']
            .value_counts()
            .rename_axis('Node')
            .reset_index(name='Count')
        )
        
        # Top-N selector
        max_nodes = node_counts.shape[0]
        top_n = st.slider(
            "Select top N nodes to display",
            min_value=5,
            max_value=min(50, max_nodes),
            value=10,
            help="Adjust to show more or fewer nodes"
        )
        top_nodes = node_counts.head(top_n)
        
        # Display as table
        st.subheader(f"Top {top_n} Nodes by Frequency")
        st.dataframe(top_nodes)
        
        # Download CSV
        csv = top_nodes.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Node Counts",
            data=csv,
            file_name=f"top_{top_n}_nodes.csv",
            mime="text/csv"
        )
        
        # Side-by-side visualizations
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### Bar Chart")
            fig_bar = px.bar(
                top_nodes,
                x='Node',
                y='Count',
                color='Count',
                color_continuous_scale='Plasma',
                title="Node Frequency Bar Chart",
                labels={'Count': 'Occurrences', 'Node': 'Node'}
            )
            fig_bar.update_layout(template=template, xaxis_tickangle=-45)
            st.plotly_chart(fig_bar, use_container_width=True)
        
        with col2:
            st.markdown("#### Donut Chart")
            fig_donut = px.pie(
                top_nodes,
                names='Node',
                values='Count',
                title="Node Distribution Donut Chart",
                hole=0.4,
                color_discrete_sequence=px.colors.qualitative.Plotly
            )
            fig_donut.update_layout(template=template)
            st.plotly_chart(fig_donut, use_container_width=True)

# ------------------------------
# 3️⃣ Delivery Trends
# ------------------------------
elif choice == "Delivery Trends":
    st.title("Time Series Trend - Top Nodes")
    if not ts_df.empty:
        top_nodes = st.multiselect("Select nodes", ts_df.columns[1:11], default=list(ts_df.columns[1:6]))
        if top_nodes:
            fig = go.Figure()
            for node in top_nodes:
                fig.add_trace(go.Scatter(x=ts_df['Date'], y=ts_df[node],
                                         mode='lines+markers', name=node,
                                         hovertemplate='Date: %{x}<br>Units: %{y}'))
            fig.update_layout(title="Top Nodes Delivery Trends", template=template,
                              xaxis_title="Date", yaxis_title="Units Delivered")
            st.plotly_chart(fig, use_container_width=True)

# ------------------------------
# 4️⃣ Predicted Delivery
# ------------------------------
elif choice == "Predicted Delivery":
    st.title("Predicted Delivery Trends (Next 7 Days)")
    if not ts_df.empty:
        top_nodes = st.multiselect("Select nodes", ts_df.columns[1:11], default=list(ts_df.columns[1:6]))
        if top_nodes:
            prediction_df = pd.DataFrame()
            last_date = ts_df['Date'].max()
            future_dates = [last_date + timedelta(days=i) for i in range(1, 8)]
            prediction_df['Date'] = future_dates

            for node in top_nodes:
                last_7_avg = ts_df[node].tail(7).mean()
                prediction_df[node] = [max(0, last_7_avg + np.random.normal(0, last_7_avg*0.05)) for _ in range(7)]

            fig = go.Figure()
            for node in top_nodes:
                # Actual
                fig.add_trace(go.Scatter(x=ts_df['Date'], y=ts_df[node],
                                         mode='lines+markers', name=f"{node} - Actual",
                                         hovertemplate='Date: %{x}<br>Units: %{y}'))
                # Predicted
                fig.add_trace(go.Scatter(x=prediction_df['Date'], y=prediction_df[node],
                                         mode='lines+markers', name=f"{node} - Predicted",
                                         line=dict(dash='dash'),
                                         hovertemplate='Date: %{x}<br>Units: %{y}'))

            fig.update_layout(title="Actual vs Predicted Delivery Trends", template=template,
                              xaxis_title="Date", yaxis_title="Units Delivered")
            st.plotly_chart(fig, use_container_width=True)

# ------------------------------
# Supply Chain Network (Improved)
# ------------------------------
elif choice == "Supply Chain Network":
    st.title("Supply Chain Network Graph")
    if not nodes_df.empty and not edges_df.empty:
        G = nx.Graph()
        # Add nodes
        for _, row in nodes_df.iterrows():
            G.add_node(row['Node'], type=row.get('Type', 'Node'))

        # Define node color map
        node_color_map = {
            'Plant': 'lightgreen',
            'Warehouse': 'lightblue',
            'Distributor': 'orange',
            'Node': 'skyblue'
        }
        
        # Determine source/target columns
        if 'Source' in edges_df.columns and 'Target' in edges_df.columns:
            src_col, tgt_col = 'Source','Target'
        else:
            src_col, tgt_col = edges_df.columns[0], edges_df.columns[1]
        
        # Add edges
        for _, row in edges_df.iterrows():
            G.add_edge(row[src_col], row[tgt_col])
        
        # Layout
        pos = nx.spring_layout(G, seed=42, k=0.5)
        
        # Edge traces
        edge_x, edge_y = [], []
        for edge in G.edges():
            x0, y0 = pos[edge[0]]
            x1, y1 = pos[edge[1]]
            edge_x += [x0, x1, None]
            edge_y += [y0, y1, None]

        edge_trace = go.Scatter(
            x=edge_x, y=edge_y,
            line=dict(width=1, color='#888'),
            hoverinfo='none',
            mode='lines'
        )

        # Node traces
        node_x, node_y, node_text, node_color, node_size = [], [], [], [], []
        for node, data in G.nodes(data=True):
            x, y = pos[node]
            node_x.append(x)
            node_y.append(y)
            node_text.append(f"{node} ({data.get('type','Node')})")
            node_color.append(node_color_map.get(data.get('type','Node'), 'skyblue'))
            node_size.append(10 + 5*G.degree[node])  # size proportional to degree

        node_trace = go.Scatter(
            x=node_x, y=node_y,
            mode='markers+text',
            text=node_text,
            textposition="top center",
            hoverinfo='text',
            marker=dict(size=node_size, color=node_color, line_width=2)
        )

        fig_network = go.Figure(data=[edge_trace, node_trace])
        fig_network.update_layout(
            title="Supply Chain Network",
            showlegend=False,
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            template=template,
            margin=dict(l=20, r=20, t=50, b=20)
        )
        st.plotly_chart(fig_network, use_container_width=True)
# ------------------------------
# 6️⃣ Edges per Plant (Enhanced)
# ------------------------------
elif choice == "Edges per Plant":
    st.title("Edges per Plant Overview")
    
    if edges_df.empty or 'Plant' not in edges_df.columns:
        st.warning("No edge data or missing ‘Plant’ column.")
    else:
        # Aggregate counts
        plant_counts = (
            edges_df['Plant']
            .value_counts()
            .rename_axis('Plant')
            .reset_index(name='Connections')
        )
        
        # Top-N selector
        max_plants = plant_counts.shape[0]
        top_n = st.sidebar.slider("Number of Plants to Show", min_value=5, max_value=min(50, max_plants), value=10)
        filtered = plant_counts.head(top_n)
        
        # Display DataFrame with sorting
        st.subheader(f"Top {top_n} Plants by Connections")
        st.dataframe(filtered.sort_values('Connections', ascending=False).reset_index(drop=True))
        
        # Export button
        csv = filtered.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Top Plants CSV",
            data=csv,
            file_name=f"top_{top_n}_plants_edges.csv",
            mime="text/csv"
        )
        
        # Side-by-side charts
        col1, col2 = st.columns([2, 3])
        with col1:
            st.markdown("#### Connections Bar Chart")
            fig_bar = px.bar(
                filtered,
                x='Plant',
                y='Connections',
                color='Connections',
                color_continuous_scale='Viridis',
                title="Edges per Plant (Bar)",
                labels={'Connections':'# of Edges'}
            )
            fig_bar.update_layout(template=template, xaxis_tickangle=-45)
            st.plotly_chart(fig_bar, use_container_width=True)
        
        with col2:
            st.markdown("#### Connections Treemap")
            fig_tree = px.treemap(
                filtered,
                path=['Plant'],
                values='Connections',
                color='Connections',
                color_continuous_scale='Viridis',
                title="Edges per Plant (Treemap)"
            )
            fig_tree.update_layout(template=template)
            st.plotly_chart(fig_tree, use_container_width=True)
