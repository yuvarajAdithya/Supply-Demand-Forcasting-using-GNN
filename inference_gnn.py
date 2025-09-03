import torch
from utils.process_data import load_supply_chain_graph
from models.supply_chain_gnn import SupplyChainGNN

# --- Load graph data ---
data = load_supply_chain_graph("data/nodes.csv", "data/edges.csv", "data/time_series.csv")

# --- Initialize model ---
model = SupplyChainGNN(input_dim=data.x.shape[1], hidden_dim=32, output_dim=1)
model.load_state_dict(torch.load("results/gnn_model.pth"))
model.eval()

# --- Run inference ---
with torch.no_grad():
    predictions = model(data).squeeze()

# Print sample predictions
print("Sample predictions (first 10 nodes):")
for i, value in enumerate(predictions[:10]):
    print(f"Node {i}: {value.item():.2f}")
