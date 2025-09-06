with open('/Users/divyanshuthakur/Downloads/ronaldo.jpg','rb') as rf:
    with open('ronaldo.jpg','wb') as wf:
        img=rf.read(200)
        k=0
        while len(img)>0 and k<1000:
            wf.write(img)
            img=rf.read(200)
            k+=1



    # f_contents = f.read()
    # print(f_contents)
    # print(f)
    # l=[]
    # for i in f:
    #     l.append([i])
    # size=10
    # c= f.read(size)
    # print(type(c))
    # while len(c)>0:
    #     print(c,end='*')
    #     if 'apple' in c or 'mango' in c:
    #         fav_fruits.write(c)
    #         #fav_fruits.seek(0)
    #     c=f.read(size)

 
    

















# import csv 
# from datetime import datetime

# with open ('Population of India.csv') as file,open ('female.txt','w') as female_file,open('male.txt','w') as male_file:

    # #read the file
    # male_pop=[]
    # reader = csv.DictReader(file)
    # male_writer=csv.writer(male_file)
    # female_writer=csv.writer(female_file)
    # header=next(reader))
    # for row in reader:
    #     state=row['State/UT']
    #     population=row['Population']
        

    #     #list of state in order of inc male pop
    #    male_writer.writerow()

        
    
#     #write to a new file with only female 
# with open('females.txt','w') as file:
#         csv_writer = csv.writer(file)
#         csv_writer.writerow(header)
#         for row in reader:
#               sex_of_row=row['Sex']
#               if sex_of_row=='Female':
#                     csv_writer.writerow(row)
#                     print(row)