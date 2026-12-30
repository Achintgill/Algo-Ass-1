#to write a program to implement linear search on a list of integers entered by a user. Display the indexif the target element is found; otherwise display an appropriate message
n= int(input("Enter the number of elements: "))
list=[]
for i in range(n):
    x= int(input("Enter the element: "))
    list.append(x)
key=int(input("Enter the element you want to search for: "))
for i in range(n):
    if list[i] == key:
        print("Element found at the index: ", i)
        break
else:
    print("Element not found in the list.")
