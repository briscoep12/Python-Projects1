import hashlib
from datetime import date, timedelta

salt = "lightlyseasoned"
hashes = {}

with open('C:\\Users\\ender\\Downloads\\users.db' ,'r') as file:
    for line in file:
        line = line.strip()
        if "hashed_password" in line or not line or line.startswith("[") or line.startswith("{") or line.startswith("}"):
            continue
        parts = line.split(',')
        if len(parts) >= 6:
            username = parts[4]
            h = parts[5]
            hashes[h] = username

start_date = date(1900, 1, 1)
end_date = date(2026, 12, 31)

current_date = start_date
while current_date <= end_date:
    pwd = current_date.strftime("%m-%d-%Y")
    h = hashlib.sha256((pwd + salt).encode()).hexdigest()
    if h in hashes:
        print(f"Plaintext password: {pwd} | Username: {hashes[h]}")
    current_date += timedelta(days=1)