items=[
    {"item":"biryani","price":150},
    {"item":"burger","price":150},
    {"item":"pizza","price":200},
    {"item":"gulab jamun","price":900}
]


class food:
    def __init__(self,name,place):
        self.name=name
        self.place=place
        self.price=0
        self.orders=[]
    def order(self):
        while True:
         user=input("select item ").lower()
         if user=="order":
                break

         for i in items:
            if user == i["item"]:
               self.orders.append(i["item"])
               self.price+=i["price"]
            if user=="order":
                break


    def total(self):
           print(self.name,"Successfully placed your order","(",self.orders,")\nlocation is",self.place)
           print("the total amount to be paid is -",self.price)     

print("select item to place your order\nbiryani\nburger\npizza\nstarters\nmandi")
print("enter order to confirm your selected order")
print("dear customer please enter your name and location :")
user=input("Enter your name : ")
user1=input("Enter your location : ")


s=food(user,user1)
s.order()
s.total()