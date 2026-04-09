
from duckduckgo_search import DDGS

results = DDGS().text("pasta recipes", max_results=3)
for r in results:
    print(r['title'], r['href'])