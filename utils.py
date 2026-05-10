import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


def create_client(provider="openai"):
    if provider == "deepseek":
        api_key = os.getenv("DEEPSEEK_API_KEY")
        base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
    elif provider == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    return OpenAI(api_key=api_key, base_url=base_url)


def call_llm(system_prompt, user_input, model="gpt-3.5-turbo", provider="openai", temperature=0.0):
    client = create_client(provider=provider)
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input},
        ],
        temperature=temperature,
    )
    return response.choices[0].message.content


def compare(text_bad, text_good):
    print("=" * 60)
    print("【坏 prompt 结果】")
    print("-" * 60)
    print(text_bad)
    print()
    print("【好 prompt 结果】")
    print("-" * 60)
    print(text_good)
    print("=" * 60)
