import re

try:
    with open("sample_text.txt", "r") as file:
        data = file.read()

    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", data)
    phones = re.findall(r"\b\d{10}\b", data)

    print("Emails Found:", emails)
    print("Phone Numbers Found:", phones)

except FileNotFoundError:
    print("Text file not found!")
except Exception as e:
    print("Error:", e)
