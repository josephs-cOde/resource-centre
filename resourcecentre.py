# Camera list
c = [
    ["Canon EOS 200D", "Camera", "Yes"],
    ["Nikon D3500", "Camera", "Yes"],
    ["Sony A6000", "Camera", "No"],
    ["Canon PowerShot A80", "Camera", "Yes"]
]

# Laptop list
l = [
    ["Dell Inspiron", "Laptop", "Yes"],
    ["HP Pavilion", "Laptop", "Yes"],
    ["Lenovo ThinkPad", "Laptop", "No"],
    ["Acer Aspire", "Laptop", "Yes"]
]

# Counting function
def count_available(items):
    count = 0
    for item in items:
        if item[2] == "Yes":
            count = count + 1
    return count

# Menu function
def go():
    print("RESOURCE CENTRE SYSTEM")
    print("5. Show how many items are available")

    x = int(input("Enter your choice: "))

    if x == 5:
        print("Cameras available:", count_available(c))
        print("Laptops available:", count_available(l))

go()