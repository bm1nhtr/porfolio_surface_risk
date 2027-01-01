# Portfolio Risk Surface

Local analysis of the portfolio value

```math
V(S_1, S_2) = w_1 S_1 + w_2 S_2 + k \sin(S_1/20)\cos(S_2/20)
```

The calculation lives in `src/`. The Streamlit app is in `app/`. Study notes are in `docs/DOC.md`. The analysis notebook is in `notebook/`.

## Setup

```bash
pip install -r requirements.txt
```

## Run the app

From the project root:

```bash
streamlit run app/app.py
```

Then open the local URL shown in the terminal.

## Slides

French and English decks are in `presentation/`.

## Layout

```text
PortfolioRiskSurface/
├── app/
│   └── app.py
├── docs/
│   ├── DOC.md
│   └── img/
│       ├── curvature_hessian.png
│       ├── directional_moves.png
│       ├── image.png
│       ├── local_behavior.png
│       ├── nonlinear_adds.png
│       ├── portfolio_3d_phi.png
│       ├── portfolio_contour_3d.png
│       ├── portfolio_contours.png
│       ├── portfolio_heatmap.png
│       └── taylor_approx.png
├── notebook/
│   └── portfolio-risk-surface.ipynb
├── presentation/
│   ├── fonts/
│   ├── portfolio_risk_surface_en.pdf
│   └── portfolio_risk_surface_fr.pdf
├── src/
│   ├── __init__.py
│   ├── curvature.py
│   ├── directions.py
│   ├── report.py
│   ├── sensitivities.py
│   ├── surface.py
│   └── taylor.py
├── template_presentation/
├── .gitignore
├── README.md
└── requirements.txt
```

