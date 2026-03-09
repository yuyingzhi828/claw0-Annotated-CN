#!/usr/bin/env python3
"""测试 DeepSeek API 连接"""
import os
from dotenv import load_dotenv
from openai import OpenAI

# 加载环境变量
load_dotenv()

# 创建客户端
client = OpenAI(
    api_key=os.getenv("MODEL_API_KEY"),
    base_url=os.getenv("MODEL_BASE_URL"),
)

print("=" * 60)
print("测试 DeepSeek API 连接")
print("=" * 60)
print(f"API Key: {os.getenv('MODEL_API_KEY')[:10]}...")
print(f"Base URL: {os.getenv('MODEL_BASE_URL')}")
print(f"Model ID: {os.getenv('MODEL_ID')}")
print("=" * 60)

# 测试 API 调用
try:
    print("\n发送测试请求...")
    response = client.chat.completions.create(
        model=os.getenv("MODEL_ID"),
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Say 'API connection successful!' in English."}
        ],
        max_tokens=50,
    )

    print("\n✅ API 连接成功！")
    print(f"\n响应内容:")
    print("-" * 60)
    print(response.choices[0].message.content)
    print("-" * 60)

except Exception as e:
    print(f"\n❌ API 连接失败: {e}")
    print(f"\n错误类型: {type(e).__name__}")
    import traceback
    traceback.print_exc()
