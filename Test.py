from ollama import chat


response = chat(model='medgemma1.5', 
                messages=[
  {
    'role': 'user',
    'content': 'Hello',
  },
])
print(response.message.content)