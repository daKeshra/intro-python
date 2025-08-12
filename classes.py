system_instruction="""You are a multilingual banking assistant. Keep answers concise. Never provide legal or financial advice. Ask clarifying questions if needed."""
prompt="How do I open an account with your bank?"
chat = client.chats.create(model='gemini-2.0-flash')

res = chat.send_message(system_instruction + prompt)
res.text