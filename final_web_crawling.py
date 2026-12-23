import logging
import sys
import requests
import re 
import csv


def get_category_list(content):
    """get_category_list takes content of home page and returns a list of books (name and url)"""
    category_regex = re.compile(r'<li>\s*<a href="(.*?)">\s*(.*?)\s*<',re.M |re.DOTALL)
    return re.findall(category_regex, content)

def get_book_list(content):
    """get_book_list takes a contant of a book list page and returns a list of list of books(name and url)"""
    book_name_regex = re.compile(r'<h3>\s*<a href="(.*?)" title="(.*?)">',re.M |re.DOTALL)
    return re.findall(book_name_regex,content)
    

def get_product_details(content):
    """get_product_details takes content of  a product page,parsess the page and returns details about a product"""
    pass


def get_page_content(url):
    """get_page_content takes a url and returns  the content of the page"""
    try:
        
       res = requests.get(url)
    except requests.exceptions.RequestException as e:
        logging.error(e)
        return None
        
    if res.ok:
        return res.text
    logging.error("can not get content from URL:"+url)
    return None

def get_next_page(content):
    """Checks the content of a book list page and returns link of the next page,returns None, if there is no more next page"""
    result = next_page_pat.findall(content)
    if len(result) == 0:
        return None
    i = url.rfind("/")
    return url[0:i+1]+result[0]


 
 
def scrape_book_info(book_info,category_name):
    """gets the content of a book details page,and parses different conponents and stores the info"""
    pass

def crawl_category (category_name, category_url):
    """crawls a particular category of books"""
    
    while True:
        print(catagory_url)
        content = get_page_content(category_url)
        """
        book_list= get_book_list(content)
        
        for book in book_list: 
            scrape_book_info(book,category_name)
        """
                        
        if get_next_page(content) is None:
            break
        category_url = naxt_page
        
def crawl_website():
    """crawl_website() is the main function that coordinates the whole crawling task"""
    
    url = "http://books.toscrape.com/index.html"
    host_name= "books.toscrape.com"
    content = get_page_content(url)
    
    
    if content=="":
        logging.critical("Got empty content from " + url)
        sys.exit(1)
    catagory_list = get_category_list(content)
    
    
    if content is None:
        logging.critical("Failed to get content form "+url)
        sys.exit(1)
    category_list = get_category_list(content)
        
    for category in category_list:
        category_url, category_name = category
        category_url = "http//"+host_name + "/" +category_url
        print(category_url)
        sys.exit(1)
        crawl_category(category_name, category_url)
        
        
if __name__=="__main__":
    # compile different regular expression petterns
    category_pat=re.compile(r'<li>\s*<a href="(catalogue/category/books/.*?)">/s*(\w+[\s\w]+\w)\s*?<',re.M| re.DOTALL)   
    next_page_pat = re.compile(r'<li class="next"><a herf="(.*?)">next</a></li>')
    logging.basicConfig(format='%(asctime)s %(message)s ',datefmt='%d/%m/%Y %I:%M:%S %p',  filename= "bookstore_crawler.log",level= logging.DEBUG)
     
    
    with open("book_list.csv","w") as csvf:
        csv_writer = csv.DictWriter(csvf,fieldnames=["Name","Category","UPC","URL","ImageURL","Price","Availabity","Description"])
        csv_writer.writeheader()
        crawl_website()