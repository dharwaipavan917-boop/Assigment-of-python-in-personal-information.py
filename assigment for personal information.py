import sys
# Step 1: User se information lena
name = input("Enter your Name: ")
age = input("Enter your Age: ")
email = input("Enter your Email: ")
phone = input("Enter your Phone Number: ")
address = input("Enter your Address: ")
university = input("Enter your University: ")
# Step 2: Dictionary me save karna
personal_info = {
    "Name": name,
    "Age": age,
    "Email": email,
    "Phone": phone,
    "Address ": address,
    "University": university
}
# Step 3: Show karna
print("\n--- Personal Information ---")
for key, value in personal_info.items():
    print(f"{key}: {value}")
# Step 4: Count / Size / Length
print("\nCount of fields:", len(personal_info))   # kitne fields hain
print("Total characters length:", sum(len(str(v)) for v in personal_info.values()))  
print("Size in memory (bytes):", sys.getsizeof(personal_info))  # actual memory size