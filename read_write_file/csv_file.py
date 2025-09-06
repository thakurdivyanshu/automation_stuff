
import csv

k=0
limit=1
with open('people-100.csv','r') as rf:

    with open('names.csv','w') as wf:
        j=csv.DictWriter(wf,fieldnames=['Index','UserId','FirstName','LastName','Sex','Email','Phone','Date_of_birth','Job Title'],delimiter=',')
        j.writeheader()
        for i in csv.DictReader(rf,delimiter=','):
            j.writerow(i)
            
           
       # print(list(j))
    #  for i in rf :
    #     print(i)
    #     print(csv.reader(i))
    #     k+=1
    #     if k>limit: break
        # line = csv.reader(i)
        
        # for c in line:
        #     print(c,end='')