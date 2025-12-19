import openai

openai.api_key = "YOUR_API_KEY"

def get_embedding(text: str):
    res = openai.Embedding.create(
        model="text-embedding-3-small",
        input=text
    )
    return res["data"][0]["embedding"]
