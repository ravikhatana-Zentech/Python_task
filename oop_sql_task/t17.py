# Create customers, orders, order_items, and products. Write SQL to find a customer’s orders, products in an order,
# order total, and most expensive order.

import mysql.connector
db = mysql.connector.connect(
    host= "localhost",
    username = "ravi_khatana",
    password = "Ravi@9979"
)

model = db.cursor()
print("connect to sql")
# model.execute("create database Task_17")
# print("database created")

model.execute("use Task_17")
print("database selected")

# deleteing for clean and easy output
model.execute("drop table Customer")
model.execute("drop table order_table")
model.execute("drop table order_item")
model.execute("drop table Product")


model.execute("create table if not exists Product(Product_id int AUTO_INCREMENT primary key, Product_name varchar(50), price int)")
db.commit()
print("Product Created.")

model.execute("create table if not exists order_item(order_item_id int AUTO_INCREMENT primary key, Product_id int,Quantity int,amount int, FOREIGN KEY(Product_id) REFERENCES Product(Product_id))")
db.commit()
print("order_item created")

model.execute("create table if not exists order_table(order_id int AUTO_INCREMENT primary key, order_item_id int, FOREIGN KEY (order_item_id) REFERENCES order_item(order_item_id))")
db.commit()
print("order_table created")

model.execute("create table if not exists Customer(Customer_id int AUTO_INCREMENT primary key,customer_name varchar(50), order_id int, FOREIGN KEY (order_id) REFERENCES order_table(order_id))")
db.commit()
print("Customer created")


#inserted data in product table

sql3 = "insert into Product(Product_name,Price) values(%s,%s)"
values3 = [('mouse',500),('keyboard',1500),('speakers',1000)]
model.executemany(sql3,values3)
print(model.rowcount," Product inserted")
db.commit()

#inserting data into order item
sql4 = "insert into order_item(Product_id,Quantity,Amount) values(%s,%s,%s)"
values4 = [(2,10,15000),(3,20,20000),(1,10,5000),(1,20,10000)]
model.executemany(sql4,values4)
db.commit()


# inserting data into order table    
sql = "insert into order_table(order_item_id) values(%s)" 
values=[(1,),(2,),(3,),(4,)]
model.executemany(sql,values)
db.commit()



sql2 = "insert into Customer(Customer_name,order_id) values(%s,%s)"
values2= [('ravi',1),('nitin',2),('kishan',3),('gopal',4)]
model.executemany(sql2,values2)


print("\n List of Product :")
model.execute("select * from Product")
products = model.fetchall() 
for p in products:
    print(p)



print("\n Order_item :")
model.execute("select * from order_item")
for o in model.fetchall():
    print(o)
    
print("\n order table :")
model.execute("select * from order_table")
for order in model.fetchall():
    print(order)
    
    
print("\n Customer table :")
model.execute("select * from Customer")
for ct in model.fetchall():
    print(ct)   
    
  
print("\n customer with maximum bill amount :")  
model.execute("""select Customer.Customer_name,order_item.amount from Customer 
              inner join order_table 
              on order_table.order_id = Customer.order_id 
              inner join order_item 
              on order_item.order_item_id = order_table.order_item_id
              where order_item.amount = (Select max(amount) from order_item) 
               """)

for max in model.fetchall():
    print(max) 
    
    
print("\n total of bill amount :")  
model.execute("""select sum(order_item.amount) as total from Customer 
              inner join order_table 
              on order_table.order_id = Customer.order_id 
              inner join order_item 
              on order_item.order_item_id = order_table.order_item_id
              
               """)

for max in model.fetchall():
    print(max) 