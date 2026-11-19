'''
Develop a Product Management System using Python OOP concepts.
Create a class named Product with the following attributes:
- product_id
- product_name
- category
- price
Requirements
1. Create a Product class with an appropriate constructor.
2. Create at least 5 product objects with different price
3. Store all product objects inside a list.
4. Implement a method display_product() to display product details.
5. Find and display the product having the second-highest price.
6. Display all products whose price is greater than ₹10,000.
7. Calculate and display the average price of all products.
8. Product must be unique on the basis of id
'''

class Product_management:
    
    def __init__(self,product_id,product_name,category,price):
        self.product_id = product_id
        self.product_name = product_name
        self.category = category
        self.price = price

    #display Product details
    def display(self):
        print(f"Product ID : {self.product_id}")
        print(f"Product Name : {self.product_name}")
        print(f"Category : {self.category}")
        print(f"Price : {self.price}")

#Made object Products with 5 Product details
products = [
    Product_management(101,"Laptop","Electronics",50000),
    Product_management(102,"Phone","Electronics",30000),
    Product_management(103,"Chair","Furniture", 8000),
    Product_management(104,"Table","Furniture", 12000),
    Product_management(105,"Headphones","Accessories", 5000)
]

#Displaying all products
for product in products:
    product.display()

#Finding Average price
total_price = sum(p.price for p in products)
average_price = total_price / len(products)
print(f"\nAverage Product Price : {average_price}\n")

#Product value greater than5 10000
for product in products:
    if product.price > 10000:
        print(f"Product Price greater than 10000 : {product.product_name,product.price}")

#Checking product ids are unique or not
product_ids = [p.product_id for p in products]
if len(product_ids) == len(set(product_ids)):
    print("\nAll Product IDs are unique.")
else:
    print("\nDuplicate Product IDs found!")

#Second highest price product
unique_prices = list(set(p.price for p in products))
unique_prices.sort(reverse = True)
second_highest_price = unique_prices[1]
print(f"\nSecond Highest Price Product : {second_highest_price}")