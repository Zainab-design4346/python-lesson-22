import array as arr
a=arr.array('i',[2,6,8,4,6,3])
print("Array:" ,a)
print("Number of occurance of 6:" ,a.count(6))
print("Index of 4:",a.index(4))
a.reverse()
print("Reversed array:",a)
a.pop(2)
print("Array after popping 3rd element",a)