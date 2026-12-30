import random

next_token_probs = {
    "The capital of France is": {" Paris": 0.92, " a": 0.05, " located": 0.03},
    "The capital of France is Paris": {".": 0.97, " a": 0.01, " ,": 0.02}
    }
context = "The capital of France is"

max_tokens = 3

for i in range(max_tokens):
    options = next_token_probs.get(context)
    if not options:
        break
    token = random.choices(list(options.keys()), weights=list(options.values()))[0]
    print(f"  step {i + 1}: picked {token!r}")
    context += token
print(context)

