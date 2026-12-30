# Find the maximum element in a list using recursion.
def find_max(numbers, n):
    if n == 1:
        return numbers[0]
    return max(numbers[n - 1], find_max(numbers, n - 1))

count = int(input("Enter the number of elements in the list: "))
numbers = []
for _ in range(count):
    numbers.append(int(input("Enter the element: ")))

if numbers:
    print("The maximum element in the list is: ", find_max(numbers, len(numbers)))
else:
    print("The list must contain at least one element.")