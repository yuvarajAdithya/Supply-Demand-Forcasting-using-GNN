"""
Generate a PowerPoint presentation for the "Supply-Demand Forecasting using GNN" project.
Creates 'final_presentation.pptx' in the repository root.

Usage (PowerShell):
  python -m pip install python-pptx
  python tools\generate_presentation.py

Notes:
- Script will try to embed images if found at these paths (optional):
  - fig/architecture.png
  - fig/model_output.png
  - fig/comparison_chart.png
  - streamlit_app/screenshots/*.png
- Edit the SLIDE_CONTENTS dict below to customize text (team, roll numbers, faculty, etc.)
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import os

OUT_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'final_presentation.pptx')

# Edit these fields before running
SLIDE_CONTENTS = {
    'project_title': 'Supply-Demand Forecasting using Graph Neural Networks (GNN)',
    'team': [
        ('Student A', 'Roll No: 12345'),
        ('Student B', 'Roll No: 12346'),
    ],
    'faculty': 'Dr. Faculty Name',
    'dept': 'Department of Computer Science, Your Institution',
    'problem_overview': {
        'title': 'Problem Overview',
        'body': (
            'Forecasting product supply and demand across a supply chain using historical transactional and network relationship data.\\n'
            'Objectives:\n- Build a GNN-based model to predict future demand per node (product/location).\\n'
            'Motivation: Improve inventory planning, reduce stockouts and overstock, and optimize distribution.'
        )
    },
    'architecture_path': 'fig/architecture.png',
    'algorithm_summary': (
        'We use a Graph Neural Network (GNN) to capture relational information between supply-chain entities.\\n'
        'Core idea: Message passing where node embeddings are updated from neighbors.\\n'
        'Key formula (message update): m_v^{(t+1)} = \u03A3_{u\u2208N(v)} M(h_u^{(t)}, h_v^{(t)}, e_{uv})\\n'
        'Update: h_v^{(t+1)} = U(h_v^{(t)}, m_v^{(t)})'
    ),
    'implementation': (
        'Tools & Libraries: Python, PyTorch, PyTorch Geometric (locally), pandas, numpy, networkx, streamlit (for UI).\\n'
        'Dataset: Custom supply-chain transaction CSVs (nodes, edges, temporal unit/weight files).\\n'
        'Size: Dataset includes nodes for products, plants, storage locations and time-series transactions over multiple months.\\n'
        'Implementation highlights: Data preprocessing in utils/process_data.py, model defined in models/supply_chain_gnn.py, Streamlit app in streamlit_app/app.py.'
    ),
    'demonstration_images': ['fig/model_output.png', 'fig/predictions_sample.png'],
    'comparative_analysis': (
        'Compared baseline (ARIMA / Prophet / MLP) vs GNN.\\n'
        'Metrics: MSE, MAE, RMSE.\\n'
        'Example results (replace with actual numbers):\\n- Baseline MLP: MSE=2500, MAE=38\\n- Prophet: MSE=2200, MAE=34\\n- GNN (ours): MSE=1500, MAE=28'
    ),
    'results_interpretation': (
        'Key findings: GNN captures relational effects, reduces error compared to non-graph baselines.\\n'
        'Strengths: Leverages network structure; better generalization for nodes with sparse data.\\n'
        'Limitations: Needs careful preprocessing; torch-geometric is tricky to install on some platforms.'
    ),
    'future_enhancement': (
        '- Hyperparameter search (Bayesian).\\n- Incorporate attention-based GNN layers.\\n- Train on larger/higher-frequency datasets.\\n- Real-time deployment with a REST API and streaming inputs.'
    ),
    'conclusion': (
        'We developed a GNN-based forecasting pipeline, validated performance improvements over baselines, and built a Streamlit demo for exploration.\\n'
        'Key learning: Graph structure provides valuable context for supply-chain forecasting tasks.'
    ),
    'references': (
        '1) Kipf & Welling, Semi-Supervised Classification with Graph Convolutional Networks, 2017.\\n'
        '2) Wu et al., A Comprehensive Survey on Graph Neural Networks, 2021.\\n'
        '3) Dataset: Project internal CSVs / Raw Dataset folder.\\n'
        '4) Tools: PyTorch, PyG, Streamlit, pandas.'
    )
}

prs = Presentation()
prs.core_properties.title = SLIDE_CONTENTS['project_title']

# helpers

def add_title_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = SLIDE_CONTENTS['project_title']
    subtitle.text = '\n'.join([f"{name} — {roll}" for name, roll in SLIDE_CONTENTS['team']]) + '\n\n' + SLIDE_CONTENTS['faculty'] + '\n' + SLIDE_CONTENTS['dept']


def add_text_slide(prs, title_text, body_text, notes=None):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    body = slide.shapes.placeholders[1].text_frame
    title.text = title_text
    body.clear()
    for i, paragraph in enumerate(body_text.split('\\n')):
        p = body.add_paragraph() if i>0 else body.paragraphs[0]
        p.text = paragraph
        p.font.size = Pt(18)
    if notes:
        slide.notes_slide.notes_text_frame.text = notes


def add_image_slide(prs, title_text, image_path, caption=None):
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title = slide.shapes.title
    title.text = title_text
    left = Inches(0.5)
    top = Inches(1.5)
    if os.path.exists(image_path):
        slide.shapes.add_picture(image_path, left, top, width=Inches(9))
        if caption:
            txBox = slide.shapes.add_textbox(Inches(0.5), Inches(6.3), Inches(9), Inches(0.7))
            tf = txBox.text_frame
            p = tf.paragraphs[0]
            p.text = caption
            p.font.size = Pt(12)
            p.alignment = PP_ALIGN.CENTER
    else:
        add_text_slide(prs, title_text, f'(Image not found at {image_path})')

# 1 Title
add_title_slide(prs)

# 2 Problem Overview
po = SLIDE_CONTENTS['problem_overview']
add_text_slide(prs, po['title'], po['body'], notes='Explain dataset sources and why forecasting matters in supply chains.')

# 3 System Architecture / Workflow
arch_path = SLIDE_CONTENTS.get('architecture_path')
if arch_path and os.path.exists(arch_path):
    add_image_slide(prs, 'System Architecture / Workflow', arch_path, caption='Input → Preprocessing → Model → Output')
else:
    arch_body = 'Input → Preprocessing → Feature Engineering → GNN Model → Predictions\\nInclude dataset sources, preprocessing steps, and model inference flow.'
    add_text_slide(prs, 'System Architecture / Workflow', arch_body)

# 4 Algorithm / Model Summary
add_text_slide(prs, 'Algorithm / Model Summary', SLIDE_CONTENTS['algorithm_summary'], notes='Highlight message passing and update functions; mention choices like GCN/GAT/GraphSAGE or custom aggregator.')

# 5 Implementation Highlights
add_text_slide(prs, 'Implementation Highlights', SLIDE_CONTENTS['implementation'], notes='Point to key files: utils/process_data.py, models/supply_chain_gnn.py, train_gnn.py, streamlit_app/app.py')

# 6 Demonstration (Output Showcase)
# Try to add first demonstration image
demo_images = SLIDE_CONTENTS.get('demonstration_images', [])
if demo_images:
    for img in demo_images:
        if os.path.exists(img):
            add_image_slide(prs, 'Demonstration — Model Output', img, caption='Sample predictions / charts')
            break
    else:
        add_text_slide(prs, 'Demonstration — Model Output', 'Model output images not found. Add images to fig/ or streamlit_app/screenshots/')
else:
    add_text_slide(prs, 'Demonstration — Model Output', 'Add model output visuals here (predictions, charts)')

# 7 Comparative Analysis
add_text_slide(prs, 'Comparative Analysis', SLIDE_CONTENTS['comparative_analysis'])

# 8 Result Interpretation
add_text_slide(prs, 'Result Interpretation', SLIDE_CONTENTS['results_interpretation'])

# 9 Future Enhancement
add_text_slide(prs, 'Future Enhancement', SLIDE_CONTENTS['future_enhancement'])

# 10 Conclusion
add_text_slide(prs, 'Conclusion', SLIDE_CONTENTS['conclusion'])

# 11 References
add_text_slide(prs, 'References', SLIDE_CONTENTS['references'])

# Save
prs.save(OUT_FILE)
print(f'Presentation saved to: {OUT_FILE}')
