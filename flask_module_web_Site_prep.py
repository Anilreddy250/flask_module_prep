from flask import Flask, render_template
import pandas as pd
import numpy as np
import json

app = Flask(__name__)

@app.route('/')
def index():
    # Generate the chart data (replacing the Streamlit chart logic)
    df = pd.DataFrame(np.random.randn(50, 2), columns=["Metric_A", "Metric_B"])
    
    # Convert data to JSON for the frontend charting library (Chart.js)
    chart_values = df.to_dict(orient='list')
    labels = list(range(50))

    return render_template('index.html', labels=labels, values=chart_values)

if __name__ == '__main__':
    app.run(debug=True)
