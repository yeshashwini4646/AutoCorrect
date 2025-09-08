from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

def predict_next(prompt):
    result = generator(prompt, max_length=len(prompt.split())+2, num_return_sequences=1)
    return result[0]['generated_text']

# Test run
if __name__ == "__main__":
    print(predict_next("Artificial Intelligence is"))
