"# Supply-Demand Forecasting using Graph Neural Networks

## 📊 Project Overview
This project implements a Graph Neural Network (GNN) based approach for supply chain demand forecasting. By modeling the supply chain as a graph, we capture complex relationships between different entities (plants, warehouses, products) and leverage these relationships for more accurate predictions.

## 🎯 Problem Statement
Traditional forecasting methods often struggle with:
- Complex interdependencies in supply chain networks
- Dynamic relationships between different entities
- Multi-dimensional data across various nodes
- Temporal patterns in supply and demand

Our GNN-based solution addresses these challenges by modeling the entire supply chain as an interconnected graph, enabling better pattern recognition and more accurate forecasting.

## 🏗️ Solution Architecture
### Graph Structure
- **Nodes**: Represent entities (plants, warehouses, products)
- **Edges**: Represent relationships and flows between entities
- **Features**: Include temporal data like:
  - Production volumes
  - Delivery quantities
  - Sales orders
  - Factory issues

### GNN Model
- 2-layer Graph Convolutional Network (GCN)
- ReLU activation functions
- Temporal feature processing
- Multi-step prediction capability

## 📈 Performance Metrics
- Training MSE: 0.946144
- Testing MSE: 1.738229
- RMSE: 1.318419

## 🚀 Features
- Real-time forecasting
- Interactive visualization dashboard
- Multi-level supply chain analysis
- Scalable architecture
- Easy-to-use interface

## 🛠️ Technical Stack
- **Python 3.11**
- **PyTorch** for GNN implementation
- **Streamlit** for web interface
- **NetworkX** for graph operations
- **Pandas** for data processing

## 📋 Prerequisites
- Python 3.11+
- pip or conda for package management
- Git (for cloning the repository)

## ⚙️ Installation & Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/yuvarajAdithya/Supply-Demand-Forcasting-using-GNN.git
   cd Supply-Demand-Forcasting-using-GNN
   ```

2. Create and activate virtual environment:
   ```bash
   python -m venv venv311
   # For Windows
   .\venv311\Scripts\activate
   # For Unix/MacOS
   source venv311/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Usage
### Training the Model
```bash
python train_gnn.py
```

### Running Inference
```bash
python inference_gnn.py
```

### Starting the Dashboard
```bash
cd streamlit_app
streamlit run app.py
```

## 📁 Project Structure
```
supply-chain-gnn-forecasting/
├── data/                   # Data processing scripts and raw data
├── models/                 # GNN model implementation
├── streamlit_app/         # Interactive dashboard
├── utils/                 # Utility functions
├── train_gnn.py          # Training script
├── inference_gnn.py      # Inference script
└── requirements.txt      # Project dependencies
```

## 📊 Data Structure
- **Nodes**: Product hierarchies, locations, facilities
- **Edges**: Supply chain relationships
- **Temporal Data**: Time-series data for each node

## 🔍 Model Details
The GNN model processes supply chain data through:
1. Graph construction from supply chain entities
2. Feature extraction and normalization
3. Message passing through GNN layers
4. Temporal pattern recognition
5. Demand prediction generation

## 🌟 Key Features Explained
1. **Graph-based Learning**: Captures complex supply chain relationships
2. **Temporal Processing**: Handles time-series data effectively
3. **Interactive Dashboard**: Real-time visualization and analysis
4. **Scalable Architecture**: Handles growing supply chain networks
5. **Easy Integration**: REST API for system integration

## 📈 Results and Visualization
The model provides:
- Demand forecasts with confidence intervals
- Supply chain network visualization
- Performance metrics and analytics
- Interactive data exploration

## 🤝 Contributing
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📝 License
MIT License

## 👥 Team
- Yuvaraj Adithya - Project Lead & Developer

## 📞 Contact
For questions and support, please open an issue in the GitHub repository.

## 🙏 Acknowledgments
- Thanks to all contributors and supporters
- Special thanks to the PyTorch and Streamlit communities" 
