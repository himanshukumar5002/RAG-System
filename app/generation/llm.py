from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_answer(query, chunks):
    """
    Takes user query and retrieved chunks, returns final LLM-generated answer.
    """
    # Step 1: Combine all chunk texts into one context block
    context = "\n\n".join([chunk.page_content for chunk in chunks])

    # Step 2: Build the prompt
    prompt = f"""Answer the question based only on the context below.
If the answer is not found in the context, say "I don't know based on the provided document."

Context:
{context}

Question: {query}

Answer:"""

    # Step 3: Call OpenAI chat model
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    answer = response.choices[0].message.content
    return answer