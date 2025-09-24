# models/summarizer.py

from transformers import pipeline

# Load summarization pipeline (uses BART by default)
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_text(text, max_length=150, min_length=40):
    """
    Summarize the input text using BART summarization model.
    """
    if not text or len(text) < 50:
        return ""

    summary_list = summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
    summary = summary_list[0]['summary_text']
    return summary

# Test code - only run when executing this script directly
if __name__ == "__main__":
    sample_text = """
    The COVID-19 pandemic has dramatically affected global economies and public health systems. 
    Many countries are racing to vaccinate their populations and mitigate the impact of the virus.
    """
    print("Original Text:", sample_text)
    print("Summary:", summarize_text(sample_text))
