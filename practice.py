# price=45
# notebook=8
# paid_amount=500
# bill_amount=45*8
# print("total bill:",bill_amount)
# change=paid_amount-bill_amount
# print("change:",change)


# x="python"
# y="is"
# z="easy to learn"
# print(x,y,z)
# print(x+y+z)


# com=3+7j
# print("Image no:",com.imag)
# print("Real no:",com.real)
# print(type(com))



# a=True
# b=True
# print(a or b)



# tupleEx=("C","Python","Java")
# print(tupleEx," Type:",type(tupleEx))
# ListEx=["c","Python","Java"]
# print(type(ListEx))
# set={1,"asfiya",'a','a',1} #unique value stored in set data type doesn't follow indexing,mutable,can't ordered
# print(set,type(set))
# dict={1:'one',2:'two'}

# quote='"I love \/Sleeping\"'
# print(quote)


# #FN=input("Enter FN:")
# #LN=input("Enter LN:")
# #fullname="".join((FN,LN))
# #print(fullname)
# s="AICW Training for      BCA "
# #print(FN[0:4])      #string slice
# print(len(s))
# print(s[-13:-1])  #reverse String
# print(s.capitalize())
# print(s.upper())
# print(s.lower())
# print(s.title())
# s1="ASFIYA"
# print(s1.isupper())
# print(s1.islower())
# print(s.replace('A','@'))
# print(s.split(' ')) # single quots will be printed on space
# print(s.split('for')) #for will be removed from list
# print(s.split())
# first="Asfiya"
# second="pathan"
# full="_".join((first,second))
# print(full)

# msg="hello"
# msg2="world"
# splited=msg.split()
# print(splited)
# final="**".join((splited))
# print(final)

# li=[True,1,2,100,'bob','alice']
# print(li)
# print(type(li))
# print(li[4:6])
# li.append('jack')
# print(li)
# li.insert(3,'asfiya')
# li.extend(['namrata','krutika'])
# li.pop()
# li.remove('bob')
# li.reverse()
# print(li)
# li.index(1)
# print(li)


# tu=(1,8,0,78,65,39)
# sortedEle=sorted(tu)
# print(tu)
# print(sortedEle)

# Employee={"Name":"Jhony","Age":32,"Salary":20000,"Company":["TCS","Reliance"]}
# #print(Employee."Name")
# print(Employee.items())
# Employee.update({"Age":38})
# print(Employee.items())
# print(Employee.keys())

# set1={1,"asfiya",1,True,90}
# set2={3,4,1,False,90,"Nishtha"}
# set3=set1.union(set2)
# print(set3)
# set4=set1.intersection(set2)
# print(set4)
# set5=set1.update({1,"dd"})
# print(set5)


# age=int(input("Enter age:"))
# if age>=0 and age<13:
#         print("child")
# elif age>=13 and age<20:
#         print("What is Your Qualification..")
# elif age>=20 and age<65:
#         print("adult")
# elif age>=65: 
#     print("senior")
# else:
#        print("Invalid Age..")


# #for i in range(6):
#   #     print(i)

# #i=0
# #while i<11:
#       # print(i)
#    #    i=i+1

# n=3
# for i in range(1,n+1):
#               print('* '* i)
    
# for i in range(n+1,1):
#               print('* '* i)




# lst=[1,5,7,3]
# for i in lst:
#         print("*"*i)

class bike:
        def __init__(self,m,y,c):
                self.model=m
                self.year=y
                self.color=c

        def speed(self):
                return "The bike is moving at 20mph"
        
        def display(self):
                return f"This is a {self.year} {self.color} {self.model} bike"
bullet=bike("Bullet",2020,"Black")
print(bullet.speed())
print(bullet.display())

a=10
b=90
sub=a-b
print(sub)

