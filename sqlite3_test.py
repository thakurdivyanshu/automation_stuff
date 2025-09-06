import sqlite3
from Employees import Employees

conn = sqlite3.connect(':memory:')

c=conn.cursor()

c.execute("""CREATE TABLE employees (
          first text,
          last text,
          pay integer
          )""")

#CRUD
def insert_emp(emp):
    query="INSERT INTO employees VALUES(:first,:last,:pay)"
    c.execute(query,{'first':emp.first,'last':emp.last,'pay':emp.pay})
    conn.commit()
    
def get_emps_by_lastname(lastname):
    c.execute("SELECT * FROM employees WHERE last=?",(lastname,))
    return c.fetchall()

def get_all_emp():
    query = "SELECT * FROM employees"
    c.execute(query)
    return c.fetchall()
 
 
def update_pay(emp,pay):
    query="UPDATE employees SET pay=:pay WHERE first=:first and last=:last"
    c.execute(query,{'first':emp.first,'last':emp.last,'pay':pay})
    conn.commit()

def remove_emp(emp):
    query="DELETE FROM employees WHERE first=:first and last=:last"
    c.execute(query,{'first':emp.first,'last':emp.last})
    conn.commit()


emp1=Employees('Praveen','Wells',1000000)
emp2=Employees('Ganesh','Wells',1200000)
emp3=Employees('Divyanshu','Thakur',1150000)

insert_emp(emp1)
insert_emp(emp2)
insert_emp(emp3)
update_pay(emp1,5000)
print(get_all_emp())

conn.close()