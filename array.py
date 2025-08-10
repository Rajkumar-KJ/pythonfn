import array as a


arr = a.array('i', [1, 2, 3, 4, 5])
print("Array module:", arr)

a.append(4)              
a.extend([5, 6])          
a.insert(1, 10)           
a.remove(3)               
print(a.pop())             
print(a.index(10))       
print(a.count(4))         
a.reverse()               
print(a.tolist()) 