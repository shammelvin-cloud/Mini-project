from models import Advertiser, Category, Ad, Search
seller=Advertiser(1,"Asha","asha@example.com")
category=Category(1,"Books")
book=Ad(101,1,1,"Python Programming Book","Beginner Python guide",450,
        "Chennai","9876543210",category_name=category.name,
        advertiser_name=seller.name,advertiser_email=seller.email)
notes=Ad(102,1,4,"Data Structures Notes","DS study material",120,"Chennai","9876543210")
print("Advertiser:",seller.display_details())
print("Category:",category.display())
print("Ad:",book.display_summary())
print("Keyword match:",book.matches_keyword("python"))
print("Search results:",[a.title for a in Search([book,notes]).search("data")])
