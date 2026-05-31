def answer_question(question, text):

    question = question.lower()

    sentences = text.split(".")

    for sentence in sentences:

        if any(word in sentence.lower() for word in question.split()):

            return sentence

    return "Sorry, I could not find an answer in the uploaded notes."