import os

# Cupboard staples, ten minutes, glossy chili-garlic noodles.
ENTRY = """Midnight Chili-Garlic Noodles (serves 1, 10 min)
Ingredients: 90g spaghetti (1:10 pasta to water), 2 tbsp olive oil, 3 garlic cloves sliced, 1 tsp chili flakes, 1 tbsp soy sauce, 1 tsp sugar, 1 tsp vinegar, 30g frozen peas or sweetcorn, black pepper.
Method: 1) Boil pasta in well-salted water 1 minute less than packet time; save 120ml pasta water. 2) Meanwhile warm oil on low, fry garlic 90 seconds until pale gold, add chili flakes 20 seconds. 3) Add soy, sugar, vinegar and 80ml pasta water; simmer 30 seconds into a glossy sauce. 4) Drain pasta, add peas, toss in pan 60-90 seconds, splashing in extra water until every strand shines. 5) Rest 30 seconds, pepper generously, eat from a warm bowl.
Pro tip: Cold pan, low heat for the garlic is the whole dish - browned garlic turns bitter, pale-gold garlic tastes sweet and nutty."""
LIMIT = 1000

assert 600 <= len(ENTRY) <= 950
assert len(ENTRY) <= LIMIT
assert ENTRY.count("\n") >= 2

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
