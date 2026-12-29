# Netflix Content Visualization

**Intern ID:** CIS996

An exploratory data analysis (EDA) and interactive visualization project built in Python using `Pandas`, `Matplotlib`, `Seaborn`, `Plotly`, and `Streamlit`. It cleans raw Netflix catalog metadata, splits multi-country and multi-genre tags, generates a 4-panel statistical report, and provides an interactive web dashboard.

## Project Structure
```text
Netflix-content-visualization/
├── data/
│   └── netflix_titles.csv       # Netflix Movies & TV Shows catalog dataset
├── src/
│   ├── __init__.py
│   ├── cleaner.py               # Missing-value handling, date parsing & tag exploding
│   └── charts.py                # 4-panel Matplotlib/Seaborn visual dashboard generator
├── app/
│   └── dashboard.py             # Interactive Plotly + Streamlit catalog explorer
├── main.py                      # CLI summary & static chart generator
├── requirements.txt             # Project dependencies
└── README.md
