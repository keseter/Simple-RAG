import ollama

response = ollama.list()
print(response)

res = ollama.chat(
    model="llama3.2",
    messages=[
        {"role":"user", "content" : "why is the sky blue?"}
    ]
)
print(res)

modelfile = """
FROM llama3.2 
SYSTEM You are James, a very smart assistant who answers questions succintly and informatively.
PARAMETER temperature 0.1 
"""