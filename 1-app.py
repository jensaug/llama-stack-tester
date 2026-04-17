from openai import OpenAI

client = OpenAI(base_url="http://localhost:8321/v1", api_key="fake")

response = client.responses.create(
    model="openai/gpt-5.4-mini",
    input="What is Llama Stack?",
)
print(response.output_text)