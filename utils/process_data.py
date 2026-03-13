import pandas as pd
import numpy as np
import torch
from torch_geometric.data import Data
import os

def load_supply_chain_graph():
    base_path = r"C:\Users\yuvar_2grespo\supply-chain-gnn-forecasting\Raw Dataset"
    
    # Load nodes
    nodes_path = os.path.join(base_path, "Nodes", "Nodes.csv")
    nodes_df = pd.read_csv(nodes_path)
    
    # Load edges (using Plant edges as primary)
    edges_path = os.path.join(base_path, "Edges", "Edges (Plant).csv")
    edges_df = pd.read_csv(edges_path)
    
    # Load time series data
    ts_path = os.path.join(base_path, "Temporal Data", "Unit", "Delivery To distributor.csv")
    ts_df = pd.read_csv(ts_path)
    
    print(f"Loaded {len(nodes_df)} nodes, {len(edges_df)} edges, and {len(ts_df)} time series entries.")
    
    # Create node features
    # Simple feature engineering: one-hot encode node types and add some temporal stats
    node_features = []
    node_ids = []
    
    for idx, row in nodes_df.iterrows():
        # Create basic features (you can expand this)
        features = [idx % 10, (idx // 10) % 5, len(str(row.get('Node', '')))]  # Simple features
        node_features.append(features)
        node_ids.append(idx)
    
    # Convert to tensors
    x = torch.tensor(node_features, dtype=torch.float)
    
    # Create edge index
    edge_list = []
    for idx, row in edges_df.iterrows():
        if 'Source' in row and 'Target' in row:
            try:
                src = int(row['Source'])
                tgt = int(row['Target'])
                if src < len(node_ids) and tgt < len(node_ids):
                    edge_list.append([src, tgt])
            except (ValueError, KeyError):
                continue
    
    if not edge_list:
        # Create a simple connected graph if no edges found
        print("No valid edges found, creating simple connected graph...")
        for i in range(len(node_ids) - 1):
            edge_list.append([i, i + 1])
            edge_list.append([i + 1, i])  # Make it undirected
    
    edge_index = torch.tensor(edge_list, dtype=torch.long).t().contiguous()
    
    # Create target values (simple synthetic targets for now)
    # In practice, you'd derive these from your time series data
    y = torch.randn(len(node_ids), 1)  # Random targets for demonstration
    
    # Create PyTorch Geometric Data object
    data = Data(x=x, edge_index=edge_index, y=y)
    
    print(f"Created graph with {data.num_nodes} nodes, {data.num_edges} edges")
    print(f"Node features shape: {data.x.shape}")
    print(f"Target shape: {data.y.shape}")
    
    return data


