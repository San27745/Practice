marks=[78,85,53,95]
total=0
for m in marks:
    total=total+m
avg=total/len(marks)
print("Average",avg)
import numpy as np
marks= np.array([78,85,53,95])
avg=marks.mean()
print("Average",avg)
marks=np.array([90])
print(marks)
marks=np.array([78,85])
print(marks)
marks=np.array([[78,85,53,95],[68,85,63,45],[78,35,50,55],[68,75,73,85]])
print(marks)
print(marks.ndim)
print(marks.shape)
print(marks.size)
print(marks.dtype)
#array creation function
print(np.zeros((3,3)))
print(np.ones((2,5)))
print(np.arange(1,16))
print(np.linspace(0,100,5))
#indexing and slicing
print(marks[0])
print(marks[:,0])
print(marks[1,2])
print(marks[0:2,:])
#Arithmetic operation
print(marks)
print(marks+2)
print(marks*2)
#Aggreagate function
print(marks.sum())
print(marks.mean())
print(marks.min())
print(marks.max())