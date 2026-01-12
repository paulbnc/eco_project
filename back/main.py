from flask import Flask, render_template, request
from data.tickers import TICKERS
from services.bates_parameters import resolve_bates_parameters

app = Flask(
    __name__,
    template_folder="../front/templates",
    static_folder="../front/static"
)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/financial_markets", methods=["GET"])
def financial_markets():
    return render_template("financial_markets.html")

@app.route("/models/bates", methods=["GET", "POST"])
def bates():
    params = None
    source = None

    if request.method == "POST":
        ticker = request.form.get("ticker")
        params, source = resolve_bates_parameters(request.form, ticker)

    return render_template(
        "bates.html",
        tickers=TICKERS,
        params=params,
        source=source
    )

if __name__ == "__main__":
    app.run(debug=True)
