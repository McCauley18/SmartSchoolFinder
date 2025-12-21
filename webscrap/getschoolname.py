import re
import pandas as pd

school_names = []

with open("../data/listnames.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue 

        parts = line.split()
        if len(parts) < 3:
            continue

        name_tokens = []
        for token in parts[2:]:
            if re.match(r"^\d", token):
                break
            name_tokens.append(token)

        if name_tokens:
            school_names.append(" ".join(name_tokens))

df = pd.DataFrame({"School Name": school_names})
df.to_csv("school_names.csv", index=False)