# Pythonの軽量イメージ
FROM python:3.11-slim

# 作業ディレクトリ作成
WORKDIR /app

# ファイルコピー
COPY . .

# 依存関係インストール（今回はほぼ何もなし）
RUN pip install --no-cache-dir -r requirements.txt

# 実行コマンド
CMD ["python", "app.py"]