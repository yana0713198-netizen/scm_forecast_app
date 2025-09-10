import os
import requests
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from statsmodels.tsa.arima.model import ARIMA

app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
news_api_key = os.getenv("NEWS_API_KEY")  # ← NewsAPIキー設定

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]
    if not file:
        return jsonify({"error": "No file uploaded"})

    # CSV読み込み
    df = pd.read_csv(file, parse_dates=["date"], index_col="date")

    # ARIMAモデル予測
    model = ARIMA(df["demand"], order=(1,1,1))
    fit = model.fit()
    forecast = fit.forecast(steps=6)

    # グラフ保存
    plt.figure(figsize=(8,4))
    plt.plot(df.index, df["demand"], label="Actual")
    plt.plot(forecast.index, forecast, label="Forecast", linestyle="--")
    plt.legend()
    plt.title("Demand Forecast")
    img_path = "static/forecast.png"
    plt.savefig(img_path)
    plt.close()

    # ニュース記事取得（サプライチェーン・経済関連）
    news_text = ""
    try:
        url = f"https://newsapi.org/v2/everything?q=supply%20chain%20OR%20logistics%20OR%20economy&language=en&sortBy=publishedAt&pageSize=3&apiKey={news_api_key}"
        res = requests.get(url)
        articles = res.json().get("articles", [])
        for a in articles:
            news_text += f"- {a['title']}: {a['description']}\n"
    except Exception as e:
        news_text = f"(News fetch failed: {e})"

    # AIコメント生成（ニュースも加味）
    prompt = f"""
Here is demand forecast data:
{forecast}

And here are recent news headlines related to supply chains:
{news_text}

Please provide a concise, practical outlook for SCM managers (3–4 sentences).
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a supply chain strategy advisor. Be concise and insightful."},
                {"role": "user", "content": prompt}
            ]
        )
        ai_comment = response.choices[0].message.content
    except Exception as e:
        ai_comment = f"AI comment could not be generated. Error: {e}"

    return jsonify({"image": img_path, "comment": ai_comment})

if __name__ == "__main__":
    app.run(debug=True)
