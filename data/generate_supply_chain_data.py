import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
from pathlib import Path

# -------------------------------
# Synthetic Supply Chain Generator
# -------------------------------

class SupplyChainDataGenerator:
    def __init__(self, seed: int = 42):
        self.random_seed = seed
        np.random.seed(self.random_seed)
        random.seed(self.random_seed)

    # ---------- Nodes ----------
    def generate_network_structure(self, n_suppliers=15, n_warehouses=8, n_retailers=25):
        nodes = []

        # Suppliers
        for i in range(n_suppliers):
            nodes.append({
                "node_id": f"S_{i}",
                "type": "supplier",
                "capacity": float(np.random.uniform(1000, 5000)),
                "location": np.random.choice(["North", "South", "East", "West"]),
                "reliability": float(np.random.uniform(0.70, 0.95)),
                "market_size": 0.0,
                "price_sensitivity": 0.0,
                "storage_cost": 0.0,
            })

        # Warehouses
        for i in range(n_warehouses):
            nodes.append({
                "node_id": f"W_{i}",
                "type": "warehouse",
                "capacity": float(np.random.uniform(2000, 8000)),
                "location": np.random.choice(["North", "South", "East", "West"]),
                "storage_cost": float(np.random.uniform(0.5, 2.0)),
                "reliability": 0.0,
                "market_size": 0.0,
                "price_sensitivity": 0.0,
            })

        # Retailers
        for i in range(n_retailers):
            nodes.append({
                "node_id": f"R_{i}",
                "type": "retailer",
                "market_size": float(np.random.uniform(500, 3000)),
                "location": np.random.choice(["North", "South", "East", "West"]),
                "price_sensitivity": float(np.random.uniform(0.1, 0.9)),
                "capacity": 0.0,
                "reliability": 0.0,
                "storage_cost": 0.0,
            })

        return pd.DataFrame(nodes)

    # ---------- Edges ----------
    def generate_edges(self, nodes_df: pd.DataFrame) -> pd.DataFrame:
        edges = []

        suppliers = nodes_df[nodes_df["type"] == "supplier"]["node_id"].tolist()
        warehouses = nodes_df[nodes_df["type"] == "warehouse"]["node_id"].tolist()
        retailers = nodes_df[nodes_df["type"] == "retailer"]["node_id"].tolist()

        # Supplier -> Warehouse
        for s in suppliers:
            hi = min(4, len(warehouses))
            k = random.randint(2, hi) if hi >= 2 else hi
            if k > 0:
                for w in random.sample(warehouses, k):
                    edges.append({
                        "source": s,
                        "target": w,
                        "connection_type": "supply",
                        "transport_cost": float(np.random.uniform(10, 50)),
                        "lead_time": int(np.random.randint(1, 7)),
                    })

        # Warehouse -> Retailer
        for w in warehouses:
            hi = min(8, len(retailers))
            k = random.randint(3, hi) if hi >= 3 else hi
            if k > 0:
                for r in random.sample(retailers, k):
                    edges.append({
                        "source": w,
                        "target": r,
                        "connection_type": "distribution",
                        "transport_cost": float(np.random.uniform(5, 25)),
                        "lead_time": int(np.random.randint(1, 3)),
                    })

        return pd.DataFrame(edges)

    # ---------- Time Series ----------
    def _is_holiday(self, date: datetime) -> bool:
        holidays = {(1, 1), (7, 4), (12, 25), (11, 24)}
        return (date.month, date.day) in holidays

    def _seasonal_factor(self, date: datetime, node_type: str) -> float:
        m = date.month
        if node_type == "retailer":
            if m in [11, 12]:
                return float(np.random.uniform(1.3, 1.8))
            elif m in [6, 7, 8]:
                return float(np.random.uniform(1.1, 1.3))
            else:
                return float(np.random.uniform(0.8, 1.2))
        else:
            return float(np.random.uniform(0.9, 1.1))

    def _weekly_factor(self, date: datetime, node_type: str) -> float:
        if node_type == "retailer" and date.weekday() in (5, 6):
            return float(np.random.uniform(1.2, 1.5))
        return float(np.random.uniform(0.9, 1.1))

    def _base_value(self, node_type: str, node_row: pd.Series) -> float:
        if node_type == "supplier":
            return float(node_row["capacity"] * np.random.uniform(0.6, 0.9))
        if node_type == "warehouse":
            return float(node_row["capacity"] * np.random.uniform(0.5, 0.8))
        return float(node_row["market_size"] * np.random.uniform(0.3, 0.7))

    def generate_time_series_data(self, nodes_df: pd.DataFrame, n_days=365) -> pd.DataFrame:
        start_date = datetime.now() - timedelta(days=n_days)
        dates = [start_date + timedelta(days=i) for i in range(n_days)]

        rows = []
        for _, node in nodes_df.iterrows():
            node_id = node["node_id"]
            node_type = node["type"]

            for i, date in enumerate(dates, start=1):
                base = self._base_value(node_type, node)
                seasonal = self._seasonal_factor(date, node_type)
                weekly = self._weekly_factor(date, node_type)
                noise = float(np.random.normal(1.0, 0.10))
                trend = 1.0 + (i / n_days) * 0.20
                external = 1.0
                if np.random.random() < 0.05:
                    external = float(np.random.uniform(0.5, 0.8))

                value = max(0.0, base * seasonal * weekly * noise * trend * external)

                rows.append({
                    "node_id": node_id,
                    "date": date.isoformat(),
                    "value": value,
                    "day_of_week": date.weekday(),
                    "month": date.month,
                    "is_holiday": int(self._is_holiday(date)),
                    "weather_impact": float(np.random.uniform(0.9, 1.1)),
                })

        return pd.DataFrame(rows)

    # ---------- Orchestrator ----------
    def generate_complete_dataset(self, out_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
        out_dir.mkdir(parents=True, exist_ok=True)

        print("▶ Generating supply chain nodes/edges ...")
        nodes_df = self.generate_network_structure()
        edges_df = self.generate_edges(nodes_df)

        print("▶ Generating time series (this may take ~10–20s) ...")
        ts_df = self.generate_time_series_data(nodes_df, n_days=365)

        print("▶ Saving CSVs ...")
        nodes_df.to_csv(out_dir / "nodes.csv", index=False)
        edges_df.to_csv(out_dir / "edges.csv", index=False)
        ts_df.to_csv(out_dir / "time_series.csv", index=False)

        print(f"✅ Done. Nodes: {len(nodes_df)} | Edges: {len(edges_df)} | TS rows: {len(ts_df)}")
        return nodes_df, edges_df, ts_df


if __name__ == "__main__":
    data_dir = Path(__file__).parent
    gen = SupplyChainDataGenerator(seed=42)
    gen.generate_complete_dataset(data_dir)
