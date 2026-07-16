from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_CHAT_MODEL
from rag.utils import safe_json_loads

client = OpenAI(api_key=OPENAI_API_KEY)

TRIPLE_PROMPT = """
Extract knowledge graph triples from the text.

Return only valid JSON as a list of objects.
Each object must have:
- subject
- relation
- object

Rules:
- Keep entities short and canonical where possible.
- Use snake_case for relation names.
- Only include facts directly supported by the text.
- No explanations.

Example output:
[
  {"subject": "OpenAI", "relation": "partnered_with", "object": "Microsoft"},
  {"subject": "Sam Altman", "relation": "ceo_of", "object": "OpenAI"}
]

Text:
"""

QUERY_ENTITY_PROMPT = """
Extract the main entities from the user query.

Return only valid JSON as a list of strings.

Query:
"""

def extract_triples(text: str):
    response = client.chat.completions.create(
        model=OPENAI_CHAT_MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": "You extract structured triples from text."},
            {"role": "user", "content": TRIPLE_PROMPT + text}
        ]
    )
    content = response.choices[0].message.content
    return safe_json_loads(content)

def extract_query_entities(query: str):
    response = client.chat.completions.create(
        model=OPENAI_CHAT_MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": "You extract entities from user queries."},
            {"role": "user", "content": QUERY_ENTITY_PROMPT + query}
        ]
    )
    content = response.choices[0].message.content
    return safe_json_loads(content)