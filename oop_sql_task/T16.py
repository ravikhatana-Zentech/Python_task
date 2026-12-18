# Repository Pattern + SQL
# Create User and UserRepository. Implement create(), get_by_id(), get_all(), update(), and delete().

from abc import ABC,abstractmethod
import mysql.connector


class user:
    def __init__(self,name):
        # self.id = id
        self.name = name 
        
class RepositryPattern(ABC):
    
    @abstractmethod
    def create():
        pass    
    
    @abstractmethod
    def get_by_id():
        pass
    
    @abstractmethod
    def get_all():
        pass
    
    @abstractmethod
    def update():
        pass
    
    @abstractmethod
    def delete():
        pass
    
    
class userRepositryInMemory(RepositryPattern):

   
    
    def __init__(self):
       self.db = mysql.connector.connect(
       host = "localhost",
       username = "ravi_khatana",
       password = "Ravi@9979",
       database = "task10"
        )
       self.model = self.db.cursor()
       print("connected to database.")
       self.model.execute("drop table user1")
       self.model.execute("create table user1(id int AUTO_INCREMENT primary key,name varchar(50))")
       self.db.commit()
        
        
    def create(self,us):
        name = [us]
        sql = "insert into user1(name) values(%s)"
        
        self.model.execute(sql,name)
        self.db.commit()
        print("user inserted successfully")
        
    def get_by_id(self,id):
        self.model.execute(f"select * from user1 where id = {id}")
        print(self.model.fetchall())
        
    def get_all(self):
        self.model.execute("select * from user1")
        users = self.model.fetchall()
        for u in users:
            print(u)
        
    def update(self,id,name):
        sql = "Update user1 SET name = %s where id = %s"
        val = (name,id)
        self.model.execute(sql,val)
        self.db.commit()
        print("user updated successfully")
        
        
    def delete(self,id):
        self.model.execute(f"delete from user1 where id = {id}")
        self.db.commit()
        print("user deleted successfully")
        

       


userRepo = userRepositryInMemory()
userRepo.create(user('Ravi').name)
userRepo.create(user('Nitin').name)
userRepo.create(user('Gopal').name)
userRepo.create(user('kishan').name)


userRepo.get_all()
userRepo.get_by_id(2)
userRepo.update(2,'NK_desai')
userRepo.delete(4)
userRepo.get_all()
