from transformers import pipeline

class AIAnswer:

    def __init__(self):
        print("Loading AI model...")
        self.generator = pipeline("text-generation", model="google/flan-t5-base")

    def answer(self, question):

        prompt = f"Explain this in simple terms: {question}"

        result = self.generator(prompt, max_length=120)

        return result[0]["generated_text"]