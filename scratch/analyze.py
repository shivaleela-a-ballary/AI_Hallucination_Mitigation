import re

with open("AI_Hallucination_Mitigation_Project_Report.tex", "r", encoding="utf-8") as f:
    text = f.read()

chapters = re.split(r"\\chapter\*?\{", text)
np_str = r"\newpage"
np_count = text.count(np_str)
print(f"Total characters: {len(text)}")
print(f"Total words: {len(text.split())}")
print(f"Total newpages: {np_count}")
print(f"Number of chapters: {len(chapters)-1}")
for i, ch in enumerate(chapters[1:], 1):
    title = ch.split('}')[0]
    words = len(ch.split())
    newpages = ch.count(np_str)
    print(f"Chapter {i}: {title} -> {words} words, {newpages} newpages")
