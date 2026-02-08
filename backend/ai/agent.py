from .openai_client import client, CHAT_MODEL
from .rag import retrieve
from .tools import create_todo, delete_todo

SYSTEM = """You are a Todo assistant.
You can:
- answer questions
- summarize todos
- create todos
- delete todos
Use tools when needed.
"""

def run_agent(user_message: str):
    try:
        context = retrieve(user_message)
    except Exception as e:
        return f"⚠️ Error retrieving context: {str(e)}"
    
    context_text = "\n".join([f"- {t['title']}" for t in context])

    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "system", "content": f"Relevant todos:\n{context_text}"},
        {"role": "user", "content": user_message},
    ]

    try:
        resp = client.chat.completions.create(
            model=CHAT_MODEL,
            messages=messages
        )
        reply = resp.choices[0].message.content
    except Exception as e:
        return f"⚠️ Error calling OpenAI API: {str(e)}"

    if user_message.lower().startswith("add "):
        title = user_message[4:]
        create_todo(title)
        return f"✅ Added todo: {title}"

    if user_message.lower().startswith("delete "):
        todo_id = int(user_message.split()[-1])
        delete_todo(todo_id)
        return f"🗑️ Deleted todo #{todo_id}"

    return reply
