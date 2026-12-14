import requests
import re
url = "https://books.toscrape.com/index.html"
response = requests.get(url)
print(response.ok)
text = response.text
print(len(text))
# result = re.findall(r'<div class="side_categories">(.*?)</div>',text,re.M|re.DOTALL)
# print(len(result))
# print(type(result))
# print(result)
category_pat = re.compile(r'<li>\s*<a href="(.*?)">(.*?)<',re.M |re.DOTALL)
result = re.findall(category_pat, text)
print(len(result))