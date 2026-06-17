def build_prompt(context, question):

    prompt = f"""
You are a helpful assistant.

Use ONLY the information provided below.

Context:
{context}

Question:
{question}

Answer:
"""

    return prompt