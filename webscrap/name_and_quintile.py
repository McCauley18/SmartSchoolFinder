import re
import pandas as pd

school_names = []
quintiles = []

with open("../data/listnames.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        parts = line.split()
        if len(parts) < 4:
            continue

        name_tokens = []
        quintile = None

        for token in parts[2:]:
            # match ONLY valid quintiles
            if token.isdigit() and int(token) in {1, 2, 3, 4, 5, 99}:
                quintile = int(token)
                break
            name_tokens.append(token)

        if name_tokens and quintile is not None:
            school_names.append(" ".join(name_tokens))
            quintiles.append(quintile)

df = pd.DataFrame({
    "School Name": school_names,
    "Quintile": quintiles
})

df.to_csv("mischool.csv", index=False)
