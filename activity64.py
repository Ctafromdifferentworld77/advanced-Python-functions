numbers=[1,2,3,4,5,6,7,8,9, 10] 
even=[x for x in numbers if x%2==0]
print(even)

mydic={str(x):x**2 for x in [1,2,3,4,5]}
print(mydic)

num=[1,2,3,4,5]
squared=list(map(lambda x:x*x,num))
print(squared)