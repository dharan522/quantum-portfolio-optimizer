from flask import Flask, render_template, request
from optimizer.qubo import build_qubo
from optimizer.solver import solve_qubo
from optimizer.utils import load_data

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/optimize', methods=['POST'])
def optimize():
    risk_factor = float(request.form['risk'])

    returns, cov_matrix, assets = load_data("data/assets.csv")

    Q = build_qubo(returns, cov_matrix, risk_factor)
    solution, value = solve_qubo(Q)

    selected_assets = [
        assets[i] for i in range(len(solution)) if solution[i] == 1
    ]

    return render_template(
        'result.html',
        assets=assets,
        solution=solution,
        selected_assets=selected_assets,
        value=round(value, 4)
    )

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)