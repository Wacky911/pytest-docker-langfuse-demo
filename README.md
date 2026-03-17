# pytest-docker-langfuse-demo

## 概要
pytest / Docker / Langfuse を試すためのサンプル

## セットアップ
pip install -r requirements.txt

# 実行
## pytest
pytest

## docker
docker build -t app .
docker run app

## langfuse
python langfuse-sample.py