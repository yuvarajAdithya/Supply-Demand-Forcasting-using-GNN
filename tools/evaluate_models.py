import os
import math
import torch
import torch.nn as nn
import numpy as np
from utils.process_data import load_supply_chain_graph
from models.supply_chain_gnn import SupplyChainGNN

CHECKPOINT_PATHS = [
    os.path.join('models', 'supply_chain_gnn.pth'),
    os.path.join('results', 'gnn_model.pth'),
]

DEVICE = torch.device('cpu')


def evaluate_model(checkpoint_path, data, hidden_dim=32):
    if not os.path.exists(checkpoint_path):
        return None

    input_dim = data.x.shape[1]
    # assuming output_dim is data.y.shape[1]
    output_dim = data.y.shape[1]

    model = SupplyChainGNN(input_dim=input_dim, hidden_dim=hidden_dim, output_dim=output_dim)
    model.to(DEVICE)
    model.load_state_dict(torch.load(checkpoint_path, map_location=DEVICE))
    model.eval()

    with torch.no_grad():
        preds = model(data.x.to(DEVICE), data.edge_index.to(DEVICE)).cpu().numpy()
        targets = data.y.cpu().numpy()

    # simple 80/20 node split (by index)
    n = preds.shape[0]
    idx = np.arange(n)
    np.random.seed(0)
    np.random.shuffle(idx)
    split = int(n * 0.8)
    train_idx = idx[:split]
    test_idx = idx[split:]

    train_preds = preds[train_idx]
    train_targets = targets[train_idx]
    test_preds = preds[test_idx]
    test_targets = targets[test_idx]

    mse_train = float(((train_preds - train_targets) ** 2).mean())
    mse_test = float(((test_preds - test_targets) ** 2).mean())
    rmse = math.sqrt(mse_test)

    return {
        'checkpoint': checkpoint_path,
        'train_mse': mse_train,
        'test_mse': mse_test,
        'rmse': rmse,
    }


if __name__ == '__main__':
    print('Loading data...')
    data = load_supply_chain_graph()

    results = []
    for ckpt in CHECKPOINT_PATHS:
        res = evaluate_model(ckpt, data)
        if res is None:
            print(f'Checkpoint not found: {ckpt}')
        else:
            results.append(res)

    if not results:
        print('No checkpoints evaluated.')
    else:
        print('\nModel performance results:')
        print('{:40s} {:>12s} {:>12s} {:>12s}'.format('checkpoint', 'Train MSE', 'Test MSE', 'RMSE'))
        for r in results:
            print('{:40s} {:12.6f} {:12.6f} {:12.6f}'.format(r['checkpoint'], r['train_mse'], r['test_mse'], r['rmse']))
