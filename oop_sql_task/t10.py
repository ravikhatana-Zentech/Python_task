# # Basic SQL + OOPCreate a products SQL table and write Python code to insert, fetch, update, and delete a product
import mysql.connector

db = mysql.connector.connect(
  host = "localhost",
  username ="ravi_khatana",
  password = "Ravi@9979",
  database = "task10"
)

mymodel = db.cursor()
# mymodel.execute("create database task10")

# mymodel.execute("create table product(id int AUTO_INCREMENT primary key, name varchar(50), price decimal, quantity int)")
# sql = "INSERT INTO PRODUCT(name,price,quantity) values(%s,%s,%s)"
# values = [
#           ("mouse",500,25),
#           ("keyboard",1500,25),
#           ("speakers",1000,50),
#           ("laptop",50000,15),
#           ("TV",18000,25)
# ]
# mymodel.executemany(sql,values)
# print(mymodel.rowcount,"record inserted")

print("all product list :")
mymodel.execute("SELECT * From product")
products = mymodel.fetchall()
for p in products:
  print(p)
  
  
print("\nfiltered product :")
mymodel.execute("SELECT * From product where quantity = 25")
products = mymodel.fetchall()
for p in products:
  print(p)
  
print("update product :")
sql = "update product SET name = %s where name = %s"
values = ("ASUS laptop","laptop")
mymodel.execute(sql,values)
db.commit()


print("\nafter update all product list :")
mymodel.execute("SELECT * From product")
products = mymodel.fetchall()
for p in products:
  print(p)
  
mymodel.execute("delete from product where id = 4")

print("\nafter deleting product list :")
mymodel.execute("SELECT * From product")
products = mymodel.fetchall()
for p in products:
  print(p)
  
  
print("using f string :")  
n = 1  
mymodel.execute(f"SELECT * From product where id = {n}")
products = mymodel.fetchall()
for p in products:
  print(p)  
  
  
db.commit()