import re

# Open the input file
with open("emails.txt", "r") as file:
    text = file.read()

# Extract email addresses
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

# Save emails to a new file
with open("extracted_emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

# Display the extracted emails
print("Extracted Email Addresses:")
for email in emails:
    print(email)

print("\nEmails have been saved to 'extracted_emails.txt'.")