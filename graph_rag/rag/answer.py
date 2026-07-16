from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_CHAT_MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

def format_context(ctx):
    graph_lines = []
    for fact in ctx["graph_facts"]:
        graph_lines.append(
            f'{fact["subject"]} -[{fact["relation"]}]-> {fact["object"]} '
            f'(source_chunk={fact.get("source_chunk")})'
        )

    chunk_lines = []
    for hit in ctx["vector_hits"]:
        chunk_lines.append(
            f'[{hit["chunk_id"]}] {hit["text"]}'
        )

    return "\n".join([
        "GRAPH FACTS:",
        *graph_lines,
        "",
        "TEXT EVIDENCE:",
        *chunk_lines
    ])

def answer_query(query, ctx):
    context = format_context(ctx)

    prompt = f"""
Answer the user query using ONLY the provided context.
If the answer is not fully supported, say what is uncertain.
Prefer grounded facts from both graph facts and text evidence.

User query:
{query}

Context:
{context}
"""

    response = client.chat.completions.create(
        model=OPENAI_CHAT_MODEL,
        temperature=0.2,
        messages=[
            {"role": "system", "content": "You are a careful Graph RAG assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content