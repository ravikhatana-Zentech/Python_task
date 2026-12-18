# OOP + SQL Relationships
# Create Customer, Order, OrderItem, and Product objects loaded from SQL so customer.orders, order.items, and item.product work.

import mysql.connector

#OOP structure
class Customer:
    def __init__(self,id,name):
        self.id = id
        self.name = name
        self.orders = []
        
        
class Order:
    def __init__(self,id):
        self.id = id
        self.items = []

class Orderitem:
    def __init__(self,id,quantity,product):
        self.id = id
        self.quantity = quantity
        self.products = product
        # self.products =[]
        
class Product:
    def __init__(self,id,name,price):
        self.id = id
        self.name = name
        self.price = price
        
db = mysql.connector.connect(
    host = "localhost",
    username = "ravi_khatana",
    password = "Ravi@9979"
)


# SQL connection and table creation
model = db.cursor()
# model.execute("create database task_18")
model.execute("use task_18")
model.execute("create table if not exists customers(id int primary key,name varchar(50))")
db.commit()
print("customer created ")
model.execute("create table if not exists products(id int primary key,name varchar(50),price int)")
db.commit()
print("Product created")
model.execute("create table if not exists orders(id int primary key, customer_id int, FOREIGN KEY(customer_id) REFERENCES customers(id))")
db.commit()
print("orders created")
model.execute("create table if not exists order_items(id int primary key,order_id int,product_id int,quantity int, FOREIGN KEY(order_id) REFERENCES orders(id), FOREIGN KEY(product_id) REFERENCES products(id) )")
db.commit()
print("order_items created") 



# inserted data to database manually for clear output     
model.executemany("insert into customers(id,name) values(%s,%s)",[(1,"Ravi")])
print(model.rowcount," records inserted to customer")
model.executemany("insert into products(id,name,price) values(%s,%s,%s)",[(1,"mouse",1000),(2,"keyboard",1500)])
print(model.rowcount," records inserted to products")

model.executemany("insert into orders(id,customer_id) values(%s,%s)",[(1,1),(2,1)])
print(model.rowcount," records inserted to orders")
model.executemany("insert into order_items(id,order_id,product_id,quantity) values(%s,%s,%s,%s)",[(1,1,1,15),(2,1,1,10),(3,2,2,10)])

print(model.rowcount," records inserted to order_items")




# data fetching from SQL table using OOP 
def get_customer(customer_id):
    
    # getting customers
    model.execute("select * from customers where id = %s",(customer_id,))
    cust = model.fetchone()
    if cust:
        customer = Customer(cust[0],cust[1])
        
        #getting customer's orders 
        model.execute("Select * from orders where customer_id = %s",(customer_id,))
        orders = model.fetchall()
        for order_data in orders:
            order = Order(order_data[0])
            
            #getting items of order
            model.execute("select * from order_items where order_id = %s",(order.id,))
            items = model.fetchall()
            for item_data in items:
                model.execute("select * from products where id = %s",(item_data[2],))
                
                product_data = model.fetchone() 
                product = Product(product_data[0],product_data[1],product_data[2])
                
                item = Orderitem(item_data[0],item_data[3],product)
            
            order.items.append(item)
            
        customer.orders.append(order)
        return customer
    else:
        return None
    
    
    

customer = get_customer(1)
if customer:
    print("customer : ",customer.name)
    for order in customer.orders:
        print("\norder ID :", order.id)
        
        for item in order.items:
            print("Product :",item.products.name)
            print("Price :",item.products.price)
            print("Quantity :",item.quantity) 
else:
    print("customer Not found")       
              
        
        
        
                