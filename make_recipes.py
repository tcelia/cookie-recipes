import json
import re
from pathlib import Path

import yaml

out_dir = Path("content/recipes")
out_dir.mkdir(parents=True, exist_ok=True)

# Clear previously generated recipe pages (keeps any file starting with "_")
for old in out_dir.glob("*.md"):
    if not old.name.startswith("_"):
        old.unlink()

with open("recipes.yaml", encoding="utf-8") as f:
    recipes = yaml.safe_load(f)


def format_ingredients(items):
    """Accepts a plain list of strings, or a list of {group, items} blocks."""
    parts = []
    for item in items:
        if isinstance(item, dict):
            parts.append(f"### {item['group']}\n\n" + "\n".join(f"- {i}" for i in item["items"]))
        else:
            parts.append(f"- {item}")
    # Plain lists stay one block; grouped lists get a blank line between groups
    if items and isinstance(items[0], dict):
        return "\n\n".join(parts)
    return "\n".join(parts)


for position, r in enumerate(recipes, 1):
    slug = re.sub(r"[^a-z0-9]+", "-", r["title"].lower()).strip("-") + f"-{int(r['year'])}"
    ingredients = format_ingredients(r["ingredients"])
    steps = "\n".join(f"{n}. {s}" for n, s in enumerate(r["steps"], 1))

    front = [
        f"title: {json.dumps(r['title'])}",
        f"year: {int(r['year'])}",
        f"weight: {position}",
    ]
    if r.get("image"):
        front.append(f"image: {json.dumps(r['image'])}")

    if r.get("extra_images"):
        front.append(f"extra_images: {json.dumps(r['extra_images'])}")

    makes = f"**Makes:** {r['makes']}\n\n" if r.get("makes") else ""
    notes = f"\n**Notes:** {r['notes']}\n" if r.get("notes") else ""

    text = f"""---
{chr(10).join(front)}
---

{r.get('story', '').strip()}

{makes}## Ingredients

{ingredients}

## Directions

{steps}
{notes}"""
    (out_dir / f"{slug}.md").write_text(text, encoding="utf-8")
    print("Wrote", slug)