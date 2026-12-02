class Advertiser:
    def __init__(self, advertiser_id, name, email):
        self.advertiser_id, self.name, self.email = advertiser_id, name, email
    def display_details(self):
        return f"{self.name} ({self.email})"

class Category:
    def __init__(self, category_id, name):
        self.category_id, self.name = category_id, name
    def display(self):
        return self.name

class Ad:
    def __init__(self, ad_id, advertiser_id, category_id, title, description, price,
                 location, contact, image_url=None, category_name=None,
                 advertiser_name=None, advertiser_email=None):
        self.ad_id, self.advertiser_id, self.category_id = ad_id, advertiser_id, category_id
        self.title, self.description, self.price = title, description, float(price)
        self.location, self.contact, self.image_url = location, contact, image_url
        self.category_name = category_name or "Other"
        self.advertiser = Advertiser(advertiser_id, advertiser_name or "Member", advertiser_email or "")
    def display_summary(self):
        return f"{self.title} | Rs.{self.price:.2f} | {self.location}"
    def matches_keyword(self, keyword):
        key=(keyword or "").casefold()
        return not key or key in self.title.casefold() or key in self.description.casefold()

class Search:
    def __init__(self, ads): self.ads=list(ads)
    def search(self, keyword="", category_id=""):
        result=[a for a in self.ads if a.matches_keyword(keyword)]
        if category_id:
            try: wanted=int(category_id)
            except ValueError: return []
            result=[a for a in result if a.category_id==wanted]
        return result
    def search_by_title(self, keyword):
        return [a for a in self.ads if a.matches_keyword(keyword)]
    def search_by_category(self, category_id):
        return self.search(category_id=category_id)
