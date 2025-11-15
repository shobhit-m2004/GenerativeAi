import tiktoken
enc=tiktoken.encoding_for_model("gpt-4o")
text="Hii my name is shobhit Mishra"
tokens=enc.encode(text)
print("Tokens",tokens)
DestructureToken=enc.decode(tokens)
print("Decode Token" , DestructureToken)