# SCM Forecast App

## 📌 概要
このアプリは、CSV ファイルをアップロードすると  
**ARIMA モデルによる需要予測**と、**最新のサプライチェーン関連ニュース**を組み合わせ、  
SCM マネージャー向けの簡潔なコメントを生成する Web アプリです。  


## スクリーンショット
以下はブラウザで実行した画面例です。
![SCM Forecast Screenshot](static/screenshot.png)



## 🛠️ 技術スタック
- Python (Flask)
- Pandas / Statsmodels (ARIMA 予測)
- Matplotlib (グラフ描画)
- OpenAI API (コメント生成)
- NewsAPI (ニュース取得)

## ▶️ 実行方法
必要ライブラリをインストール
   pip install -r requirements.txt


APIキーを環境変数に設定

setx OPENAI_API_KEY "your_openai_api_key"
setx NEWS_API_KEY "your_newsapi_key"



サーバー起動
python app.py


ブラウザでアクセス
http://127.0.0.1:5000/

📊 使用例
CSVファイルをアップロードすると需要予測グラフが生成されます

最新ニュースと連動した AI コメントが返されます


scm_forecast_app/
├── app.py              # Flask アプリ
├── requirements.txt    # 必要ライブラリ
├── README.md           # プロジェクト説明
├── templates/
│   └── index.html      # フロントエンド
└── static/
    └── forecast.png    # 予測グラフ（自動生成）


