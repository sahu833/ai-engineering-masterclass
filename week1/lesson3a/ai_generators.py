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

print(list(chunk_text("abcdefghij", size=4, overlap=1)))

### Part 3 - Streaming Generator Example

import time
def fake_stream(answer: str):
    for word in answer.split(" "):
        time.sleep(0.2)            # simulate network delay between pieces
        yield word + " "

for piece in fake_stream("RAG augments the prompt, not the output"):
    print(piece, end="", flush=True)