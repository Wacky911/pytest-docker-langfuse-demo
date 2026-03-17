from dotenv import load_dotenv
import os
from langfuse import observe
from langfuse.openai import OpenAI

# .env読み込み
load_dotenv()

# Langfuse/OpenAI は環境変数から自動で読む
# 必要な環境変数:
# LANGFUSE_PUBLIC_KEY
# LANGFUSE_SECRET_KEY
# LANGFUSE_HOST
# OPENAI_API_KEY

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

@observe(name="test-run")
def main():
    response = client.chat.completions.create(
        name="openai-call",  # Langfuse上での generation 名
        model="gpt-5-mini-2025-08-07",
        messages=[{"role": "user", "content": "車の同時査定をする。使えるフレーズ集を考えて"}]
    )

    content = response.choices[0].message.content
    print(content)
    return content

if __name__ == "__main__":
    main()