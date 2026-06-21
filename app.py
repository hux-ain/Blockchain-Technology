from flask import Flask, render_template, request
from blockchain_api.explorer_api import fetch_wallet_transactions
from analytics.risk_scanner import analyze_risk_score
from analytics.analyzer_engine import generate_analysis_report
from flask import jsonify

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    transaction_list = []
    risk_level = 0
    analysis_report = ""
    
    if request.method == "POST":
        wallet_address = request.form.get("wallet")
        transaction_list = fetch_wallet_transactions(wallet_address)
        risk_level = analyze_risk_score(transaction_list)
        analysis_report = generate_analysis_report(
            risk_level,
            transaction_list
        )
        
        return render_template(
            "dashboard.html",
            transactions=transaction_list,
            risk=risk_level,
            analysis=analysis_report,
            wallet=wallet_address
        )
    
    return render_template("index.html")

@app.route("/recent-transactions")
def recent_transactions():
    sample_wallet = "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"
    data = fetch_wallet_transactions(sample_wallet)
    recent = []
    
    for tx in data[:5]:
        recent.append({
            "hash": tx["hash"],
            "sender": tx["from"],
            "receiver": tx["to"],
            "eth_amount": round(
                int(tx["value"]) / 1000000000000000000,
                5
            )
        })
    
    return jsonify(recent)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
