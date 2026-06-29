import re
with open("input.txt", "r") as file:
    text = file.read()
emails = re.findall(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    text
)
print("\nExtracted Email Addresses:")
for email in emails:
    print(email)

with open("output.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")
print("\nEmail extraction completed successfully!")
print("Total emails found:", len(emails))