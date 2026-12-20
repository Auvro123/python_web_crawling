import csv

field_names = ["Name","Author","Pubnisher","Price", "catagory"]

book1 = ["Computer Programming Part  1","Tamim Shahriar Subeen","Onnorokom Prokashoni", "240.00","programing"]
book2 = ["Computer Programming Part  2","Tamim Shahriar Subeen","Dimik Prokashoni", "250.00","programing"]
book3 = ["Learn Programming with Python ","Tamim Shahriar Subeen","Dimik Prokashoni", "200.00","programing"]

# book1 = {"Name":"Computer Programming ,Part  1","Author" : "Tamim Shahriar Subeen","Pubnisher":"Onnorokom Prokashoni", "Price":"240.00"}
# book2 = {"Name":"Computer Programming ,Part  2","Author":"Tamim Shahriar Subeen","Pubnisher":"Dimik Prokashoni", "Price":"240.00"}
# book3 = {"Name":"Learn Programming with Python ","Author":"Tamim Shahriar Subeen","Pubnisher":"Dimik Prokashoni", "Price":"200.00"}

book_list = [book1,book2,book3]

with open("book_list.csv","w") as csvf:
    csv_writer = csv.writer(csvf,delimiter=',',quotechar="/",quoting=csv.QUOTE_MINIMAL)
    csv_writer.writerow(field_names)
    
    # csv_writer = csv.DictWriter(csvf,fieldnames=field_names)
    # csv_writer.writeheader()
    
    csv_writer.writerows(book_list)
