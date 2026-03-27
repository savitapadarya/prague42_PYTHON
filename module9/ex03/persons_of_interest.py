#!/usr/bin/env python3
women_scientists = {
"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
"cecilia": { "name": "Cecila Payne", "date_of_birth": "2000" },
"lise": { "name": "Lise Meitner", "date_of_birth": "1978" },
"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}
# Sort the scientists by date_of_birth
sorted_scientists = sorted(
    women_scientists.values(),  # only the inner dictionaries
    key=lambda x: x["date_of_birth"]
)

# Print in the desired format
for scientist in sorted_scientists:
    print(f"{scientist['name']} is a great scientist born in {scientist['date_of_birth']}.")