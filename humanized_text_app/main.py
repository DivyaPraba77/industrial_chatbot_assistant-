import spacy

# Load the spaCy model for English
nlp = spacy.load("en_core_web_sm")

def humanize_text(ai_text):
    """
    Convert AI-generated text into humanized sentences.
    """
    doc = nlp(ai_text)
    humanized_sentences = []

    for sentence in doc.sents:
        # Process each sentence to enhance readability
        humanized_sentence = sentence.text.capitalize()
        humanized_sentences.append(humanized_sentence)

    return " ".join(humanized_sentences)

def main():
    # Example AI-generated text
    ai_text = "this is an example of ai generated text. it needs to be humanized."

    # Convert AI text to humanized text
    humanized_text = humanize_text(ai_text)
    print("Humanized Text:", humanized_text)

if __name__ == "__main__":
    main()