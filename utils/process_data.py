import pandas as pd
import os

def load_supply_chain_graph():
    base_path = r"C:\Users\yuvar_2grespo\supply-chain-gnn-forecasting\raw dataset"
    
    # Nodes
    nodes_path = os.path.join(base_path, "Nodes", "Nodes.csv")
    nodes_df = pd.read_csv(nodes_path)
    
    # Edges
    edges_path = os.path.join(base_path, "Edges", "Edges (Plant).csv")
    edges_df = pd.read_csv(edges_path)
    
    # Time Series
    ts_path = os.path.join(base_path, "Temporal Data", "Unit", "Delivery To distributor.csv")
    ts_df = pd.read_csv(ts_path)
    
    print(f"Loaded {len(nodes_df)} nodes, {len(edges_df)} edges, and {len(ts_df)} time series entries.")
    
    return nodes_df, edges_df, ts_df


