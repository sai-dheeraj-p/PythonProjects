a1="-"*69
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
    def display_info(self):
        print(self.title,self.author)
book_1=Book("a","drj")
book_2=Book("b","link")
book_1.display_info()
book_2.display_info()
print(a1)
#changing author
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
    def display_info(self):
        print(self.title,self.author)
    def change_author(self,new_author):
        self.author=new_author
book_1=Book("a","drj")
book_2=Book("b","link")
book_1.display_info()
book_2.display_info()
book_1.change_author("feb")
book_1.display_info()
book_2.display_info()
print(a1)
class Employee():
    company="TechCorp"
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def info(self):
        return f"name : {self.name}, salary:{self.salary}, company :{self.company}"

emp_1=Employee("drj",1000)
emp_2=Employee("link",2000)
info1=emp_1.info()
info2=emp_2.info()
print(info1)
print(info2)
Employee.company="Valve"
info1=emp_1.info()
info2=emp_2.info()
print(info1)
print(info2)
print(a1)
#class method : cls
class Employee():
    company="TechCorp"
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def info(self):
        return f"name:{self.name},salary:{self.salary},company:{Employee.company}"
    @classmethod
    def change_company(cls,new_company):
        cls.company=new_company
emp_1=Employee("drj",57)
emp_2=Employee("mar",49)
i1=emp_1.info()
i2=emp_2.info()
print(i1)
print(i2)
Employee.change_company("Valve")
i1=emp_1.info()
i2=emp_2.info()
print(i1)
print(i2)
print(a1)