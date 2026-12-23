import requests
import re

url = "https://books.toscrape.com/index.html"
url2 = "https://books.toscrape.com/catalogue/category/books/travel_2/index.html"

response = requests.get(url)
print(response.ok)
text = response.text
print(len(text))

# result = re.findall(r'<div class="side_categories">(.*?)</div>',text,re.M|re.DOTALL)
# print(len(result))
# print(type(result))
# print(result)

category_pat = re.compile(r'<li>\s*<a href="(.*?)">\s*(.*?)\s*<',re.M |re.DOTALL)
result = re.findall(category_pat, text)
print(len(result))

resp = requests.get(url2)
text = resp.text
text = text.replace('\n','')

book_pat = re.compile(r'<h3><a href="(.*?)" title="(.*?)">')
result2 = re.findall(book_pat, text)

print(len(result))
print(result[0])
print(result[1])
print(result)

next_page = re.findall(r'<li class="next"><a href="(.*?)">next</a></li>',text)
print(next_page)

i = url2.rfind('/')
print(i)
print(url2 [0:i])
print(url2 [0:i+1])

url3  = url3[0:i+1] + "page-2.html"
print(url3) 
src = "../../media/cache/dd/29/dd29147b962e4480491cac5bce4le4e4.jpg" 
alt="The Exilend"
