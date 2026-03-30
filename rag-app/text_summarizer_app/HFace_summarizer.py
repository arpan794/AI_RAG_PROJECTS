from transformers import pipeline

summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)

def summarizer_text(text, max_length=130, min_length=30):
    summary = summarizer(
        text,
        max_length=max_length,
        min_length=min_length
    )
    return summary[0]["summary_text"]