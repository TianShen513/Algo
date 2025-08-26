# Read the number of names to be processed
count = int(input())

# Get the names and print greetings immediately
list = []
for _ in range(count):
    name = input()
    list.append(name)

for name in list:
    print("Hello, " + name + "!")
