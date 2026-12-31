def present(slides):
    print("  [presentation started]")
    for slide in slides:
        print(f"  [about to show {slide}]")
        yield slide
    print("  [presentation finished]")

session = present(["Title", "Targeting", "Segmentation"])
print("Session created")
print(next(session))
print(list(session))
print(list(session))

squares = (x * x for x in range(4))
print(next(squares))
print(list(squares))