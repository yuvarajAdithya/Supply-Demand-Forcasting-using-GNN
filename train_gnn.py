import torch
import torch.nn as nn
import torch.optim as optim
from utils.process_data import load_supply_chain_graph
from models.supply_chain_gnn import SupplyChainGNN
import os

print("Loading supply chain graph...")
data = load_supply_chain_graph()
print("Graph loaded successfully!")

# Auto-detect dimensions
input_dim = data.x.shape[1]
output_dim = data.y.shape[1]  # from Data object
hidden_dim = 32  # can tune

print(f"Input dimension: {input_dim}")
print(f"Output dimension: {output_dim}")
print(f"Hidden dimension: {hidden_dim}")

# Define model, loss, optimizer
model = SupplyChainGNN(input_dim, hidden_dim, output_dim)
criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.01)

# Training loop
print("Training GNN model...")
model.train()
epochs = 50
for epoch in range(epochs):
    optimizer.zero_grad()
    out = model(data.x, data.edge_index)
    target = data.y
    loss = criterion(out, target)
    loss.backward()
    optimizer.step()
    if (epoch + 1) % 10 == 0:
        print(f"Epoch [{epoch+1}/{epochs}], Loss: {loss.item():.4f}")

# Create results directory if it doesn't exist
os.makedirs("results", exist_ok=True)

# Save model
torch.save(model.state_dict(), "results/gnn_model.pth")
print("Model saved to results/gnn_model.pth")

# Also save to models directory for inference
torch.save(model.state_dict(), "models/supply_chain_gnn.pth")
print("Model also saved to models/supply_chain_gnn.pth")

print("Training completed successfully!")

