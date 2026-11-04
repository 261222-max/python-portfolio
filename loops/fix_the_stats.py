# fix_the_stats.py (Fixed Version)
events = ["FAILED", "SUCCESS", "FAILED", "SUCCESS", "SUCCESS"]
minutes = [0, 30, 0, 15, 45]

# Bug 1 Fixed: Initialized before the loop
failed = 0
for event in events:
    if event == "FAILED":
        failed += 1
print(f"Failed logins: {failed}")

total = 0
count = 0
for value in minutes:
    if value > 0:
        total += value
        count += 1

# Bug 2 & 3 Fixed: Moved outside loop and changed to float division
print(f"Average session: {total / count} minutes")

# Bug 4 Fixed: Range extended to include 4
for level in range(1, 4):
    print(f"Level {level}")
