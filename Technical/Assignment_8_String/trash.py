
class Product:
    # Constructor
    def __init__(self, product_id, product_name, category, price):
        self.product_id = product_id
        self.product_name = product_name
        self.category = category
        self.price = price

    # Method to display product details
    def display_product(self):
        print("Product ID:", self.product_id)
        print("Product Name:", self.product_name)
        print("Category:", self.category)
        print("Price: ₹", self.price)
        print("-" * 30)


# Creating product objects
products = [
    Product(101, "Laptop", "Electronics", 55000),
    Product(102, "Mobile", "Electronics", 25000),
    Product(103, "Chair", "Furniture", 8000),
    Product(104, "Table", "Furniture", 12000),
    Product(105, "Headphones", "Accessories", 5000)
]


# Display all products
print("----- ALL PRODUCTS -----")
for product in products:
    product.display_product()


# Find product with the second-highest price
unique_prices = list(set(p.price for p in products))
unique_prices.sort(reverse=True)

second_highest_price = unique_prices[1]

print("\n----- SECOND HIGHEST PRICED PRODUCT -----")
for product in products:
    if product.price == second_highest_price:
        product.display_product()


# Display products whose price is greater than ₹10,000
print("\n----- PRODUCTS ABOVE ₹10,000 -----")
for product in products:
    if product.price > 10000:
        product.display_product()


# Calculate average price
total_price = sum(p.price for p in products)
average_price = total_price / len(products)

print("\nAverage Product Price: ₹", average_price)


# Check product ID uniqueness
product_ids = [p.product_id for p in products]

if len(product_ids) == len(set(product_ids)):
    print("\nAll Product IDs are unique.")
else:
    print("\nDuplicate Product IDs found!")
