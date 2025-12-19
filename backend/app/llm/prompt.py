def build_prompt(chunks, question):
    context = "\n\n".join(c.content for c in chunks)

    return f"""
Use the context below to answer the question.

Context:
{context}

Question:
{question}
"""
