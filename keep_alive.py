# keep_alive.py
from flask import Flask
from threading import Thread
import os  # osライブラリをインポート

app = Flask('')


@app.route('/')
def home():
    return "Tsurutaro bot is alive."


def run():
    # Renderが指定するポートで待ち受けるように変更
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)


def keep_alive():
    t = Thread(target=run)
    t.start()
