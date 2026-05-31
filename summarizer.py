def generate_summary(text):

    sentences = text.split(".")

    summary = ".".join(sentences[:5])

    return summary
    
