from textblob import TextBlob

def autocorrect_text(text):
    blob = TextBlob(text)
    return str(blob.correct())

# Test run
if __name__ == "__main__":
    print(autocorrect_text("Ths is an exmple of erors"))
