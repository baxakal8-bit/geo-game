import re

with open(r"c:\Users\Bax\Desktop\github repos\karpathy-jobs\GEO GAME\standalone.html", "r", encoding="utf-8") as f:
    content = f.read()

with open(r"c:\Users\Bax\Desktop\github repos\karpathy-jobs\GEO GAME\countries_generated.js", "r", encoding="utf-8") as f:
    replacement = f.read()

# The regex looks for const worldData = [ ... ];
# We use re.DOTALL so .* matches newlines
pattern = r"const worldData = \[.*?\];"

new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)

with open(r"c:\Users\Bax\Desktop\github repos\karpathy-jobs\GEO GAME\standalone.html", "w", encoding="utf-8") as f:
    f.write(new_content)

print("Successfully injected worldData array into standalone.html!")
