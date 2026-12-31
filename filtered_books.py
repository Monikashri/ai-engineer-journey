import json

#Read json file os 10 books
with open("books.json","r",encoding="utf-8") as f:
    books = json.load(f)

filtered=[
    b for b in books
    #if b["genre"] == "Programming" and b["in_stock"]
    if b["year"] > 2010
]

with open("filtered_book.json","w",encoding="utf-8") as f:
    json.dump(filtered, f, indent=2)
print(f"Saved {len(filtered)} books")