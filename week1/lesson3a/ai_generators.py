### Part 1 - List and Generator size comparision
import sys
as_list = [x * x for x in range(1_000_000)]
as_generator = (x * x for x in range(1_000_000))
print("list bytes:     ", sys.getsizeof(as_list))
print("generator bytes:", sys.getsizeof(as_generator))

### Part 2 - Chunking text into overlapping pieces

def chunk_text(text: str, size: int, overlap: int):
    if not 0 <= overlap < size:
        raise ValueError("need 0 <= overlap < size")
    step = size - overlap
    for start in range(0, len(text), step):
        
        yield text[start:start + size]
        if start + size >= len(text):
                break
        

print(list(chunk_text("abcdefg", size=4, overlap=2)))


### Part 3 - Streaming Generator Example

import time
def fake_stream(answer: str):
    for word in answer.split(" "):
        time.sleep(0.2)            # simulate network delay between pieces
        yield word + " "

for piece in fake_stream("RAG augments the prompt, not the output"):
    print(piece, end="", flush=True)

### Part 4 - Chunking example
def batched(items, size: int):
    if isinstance(size, bool) or not isinstance(size, int):
        raise TypeError("size must be an integer")
    if size < 1:
        raise ValueError("size must be at least 1")
    current = []
    for item in items:              # works for ANY iterable: list, generator, file...
        current.append(item)
        if len(current) == size:    # batch is full
            yield current
            current = []            # start a NEW list, don't clear the old one
    if current:                     # leftover items after the loop (the "3" in 10, 10, 3)
        yield current

docs = [f"doc_{i}" for i in range(23)]
assert [len(b) for b in batched(docs, 10)] == [10, 10, 3]
assert [len(b) for b in batched((f"doc_{i}" for i in range(23)), 10)] == [10, 10, 3]
assert list(batched([], 10)) == []
try:
    list(batched(docs, 0))
    raise AssertionError("size=0 was not rejected")
except ValueError:
    pass   

### Part 5 - Example 2

chunks = (c for c in ["Hel", "lo", "!"])
pieces = []
for c in chunks: 
    print(c, end="",flush=True) 
    pieces.append(c)
full = "".join(pieces)
print("\nLogged:", repr(full))