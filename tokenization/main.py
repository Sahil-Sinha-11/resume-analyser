import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hey there! My Name is Sahil "
tokens = enc.encode(text)


print("tokens",tokens)

#    tokens [25216, 1354, 0, 3673, 7317, 382, 50610, 311, 220]

print("decoded",enc.decode([25216, 1354, 0, 3673, 7317, 382, 50610, 311, 220]))