import os

# One-line entry: a tiny invented holiday for today, name plus celebration.
# Revised after a local run: celebration is doable today, under 140 chars.
LINE = "National Leftover Appreciation Day: reheat yesterday's lunch, eat it somewhere sunny, and thank past-you for cooking."
assert 1 <= len(LINE) <= 140

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
