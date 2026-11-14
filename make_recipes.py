from pathlib import Path
import re
import yaml
import json

out_dir = Path("content/recipes")
out_dir.mkdir(parents=True, exist_ok=True)

with open("recipes.yaml", encoding="utf-8") as f:
    recipes = yaml.safe_load(f)

for r in recipes:
    slug = re.sub(r"[^a-z0-9]+", "-", r["title"].lower()).strip("-")
    tags = ", ".join(f'"{t}"' for t in r.get("tags", []))
    ingredients = "\n".join(f"- {i}" for i in r["ingredients"])
    steps = "\n".join(f"{n}. {s}" for n, s in enumerate(r["steps"], 1))

    details = []
    if r.get("prep_time"):
        details.append(f"**Prep:** {r['prep_time']}")
    if r.get("bake_time"):
        details.append(f"**Bake:** {r['bake_time']}")
    if r.get("makes"):
        details.append(f"**Makes:** {r['makes']}")
    details_line = " | ".join(details)

    text = f"""---
title: "{r['title']}"
description: {json.dumps(r.get('description', ''))}
date: {r['date']}
tags: [{tags}]
---

{details_line}

## Ingredients

{ingredients}

## Instructions

{steps}
"""
    (out_dir / f"{slug}.md").write_text(text, encoding="utf-8")
    print("Wrote", slug)