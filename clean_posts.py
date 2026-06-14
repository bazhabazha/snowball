import json
import re

with open("extracted_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# The HTML parser extracted everything, including nested elements.
# Let's filter out the nested ones by looking at the HTML structure,
# or simply sort by length of text and eliminate subsets.

posts = data.get("posts", [])
# A full post is likely to have "timeline__item__main" in the html
real_posts = [p for p in posts if 'timeline__item__main' in p['html']]

# clean text
for p in real_posts:
    text = p['text']
    # remove the ui elements like ,  etc
    text = re.sub(r'[\ue600-\ue6ff]', '', text)
    # remove repeating newlines
    text = re.sub(r'\n+', '\n', text).strip()
    p['clean_text'] = text

data['real_posts'] = real_posts
with open("extracted_data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Cleaned. Found {len(real_posts)} full posts.")
