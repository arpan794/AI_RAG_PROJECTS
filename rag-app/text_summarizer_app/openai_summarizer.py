from openai import OpenAI

client = OpenAI()

def summarize_text(text, max_length=130, min_length=30):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a professional text summarizer."
            },
            {
                "role": "user",
                "content": f"Summarize the following text:\n\n{text}"
            }
        ],
        max_tokens=max_length
    )

    return response.choices[0].message.content
