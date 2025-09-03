How to Run

Contents:
1) Source code / scripts:
   - Python.ipynb  (enhanced, annotated notebook)
   - reproduce_visuals.py             (standalone script to regenerate figures)

2) Visualisations (images/PDF):
   - /figures/*.png                   (all charts as PNGs)
   - Summary.pdf            (concise PDF summary with explanations)

3) Dataset:
   - Ecommerce_Transactions_Data.csv  (place in the same folder to run)

How to reproduce:
A) Notebook (recommended):
   - Open Python.ipynb in Jupyter/VS Code.
   - Ensure Ecommerce_Transactions_Data.csv is in the same folder.
   - Run all cells. Figures are saved to ./figures.

B) Script (quick):
   - Ensure Python 3 + pandas + matplotlib are installed.
   - Ensure Ecommerce_Transactions_Data.csv is in the same folder.
   - Run:  python reproduce_visuals.py
   - Figures will be written to ./figures

Notes:
- Revenue analytics exclude cancellations and non-positive quantities.
- TotalAmount = Price * Quantity is created explicitly in both notebook and script.
- All charts include titles, axis labels, and brief interpretations in the notebook.
