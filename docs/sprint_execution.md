# 3. SPRINT PLANNING AND EXECUTION METHODOLOGY

## 3.1 SPRINT I — Data Foundation & Initial Architecture

### 3.1.1 Objectives with User Stories of Sprint I
- Objectives: Establish foundation for the GNN forecasting system by performing data collection, preprocessing, exploratory analysis, graph construction, and implementing initial baselines and visualizations.
- User Stories: Data ingestion and cleaning; graph construction with node/edge definitions; initial GNN architecture and basic visualization for inspection.

### 3.1.2 Functional Document
- Input Parameters: Node data (products, locations), edge data (supply relations, lead-times), temporal data (sales, production, deliveries), ancillary features (inventory, promotions, seasonality).
- Process: Data cleaning → Timestamp alignment → Feature engineering → Graph construction → Train/validation/test split (time-based) → Baseline model experiments.
- Output: Cleaned datasets, graph dataset, baseline forecasts, evaluation metrics (MSE, MAE, RMSE), and basic visualizations.

### 3.1.3 Architecture Document
- Layers: Data Layer (CSV/raw storage & versioning) → Graph Processing Layer (graph build, features) → Model Layer (initial GNN) → Prediction & Visualization Layer (plots, dashboard).
- Workflow: Data Source → Preprocessing → Graph Construction → Initial GNN Training → Evaluation → Visualization.
- Technologies: Python, Pandas, NumPy, NetworkX, PyTorch, PyTorch Geometric, Streamlit.

### 3.1.4 Outcome of Objectives / Result Analysis
- Data pipeline completed; processed dataset ready for modeling; heterogeneous graph constructed and validated; initial GNN prototype trained and demonstrated lower MSE vs naive baseline; visualization dashboard operational.

### 3.1.5 Sprint Retrospective
- What went well: Successful data cleaning, graph construction, working prototype.
- Improvements: Need more feature engineering, larger-scale graph optimization, extended validation.
- Action items: Expand features, prepare for hyperparameter tuning and optimization in Sprint II.

## 3.2 SPRINT II — Model Refinement, Optimization & Production Readiness

### 3.2.1 Objectives with User Stories of Sprint II
- Objectives: Refine and optimize the GNN model (hyperparameter tuning, temporal-spatial integration), compare with baselines, and add interpretability and visualization for stakeholders.
- User Stories: As an ML engineer I need model tuning and validation; as an analyst I need comparison plots and feature importance; as a product owner I need a deployable dashboard/API.

### 3.2.2 Functional Document
- Tasks: Model optimization (Bayesian/Grid/Random search), cross-validation across time-windows, comparative evaluation vs ARIMA/Prophet/baselines, uncertainty estimation, interpretability visualizations.
- Outputs: Tuned model artifacts, performance reports (MSE/MAE/RMSE), uncertainty measures, feature/attention visualizations, saved model files for deployment.

### 3.2.3 Architecture Document
- Expanded Workflow: Data Layer → Preprocessing → Model Training → Hyperparameter Tuning → Evaluation → Visualization → Output.
- Enhancements: Model Selection Module, Visualization Layer for interpretation (bar charts, importance ranking), API endpoints for forecasts, automated retraining pipeline.
- Technologies: Python, PyTorch, PyTorch Geometric, Scikit-learn, XGBoost (for baselines), Matplotlib, Seaborn, Joblib.

### 3.2.4 Outcome of Objectives / Result Analysis
- Expected outcomes: Improved forecast accuracy after tuning, robust cross-validated performance, clear comparative analysis vs baselines, and deployable model artifact with visualization.

### 3.2.5 Sprint Retrospective
- What went well: Effective tuning and visualization (expected), clearer model-selection criteria.
- Challenges: Computational cost for tuning and scalability concerns; model interpretability trade-offs.
- Next steps: Deploy model as API/Streamlit app, integrate real-time inputs, broaden validation datasets.
