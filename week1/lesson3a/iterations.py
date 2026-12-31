slides = ["Title", "Targeting", "Segmentation"]   # the deck (iterable)
clicker = iter(slides)                            # pick up a clicker (iterator)

print(next(clicker))
print(next(clicker))
print(next(clicker))
# print(next(clicker))   # one click past the last slide

clicker = iter(slides)
while True:
    try:
        slide = next(clicker)
    except StopIteration:      # the loop's built-in "presentation over" check
        break
    print(slide)