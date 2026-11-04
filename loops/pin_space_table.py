# pin_space_table.py
# Calculating PIN brute-force time horizons

GUESSES_PER_SECOND = 10

for digits in range(4, 9):
    combinations = 10 ** digits
    total_seconds = combinations // GUESSES_PER_SECOND
    
    minutes = total_seconds // 60
    days = total_seconds // (24 * 3600)
    
    print(f"{digits} digits: {combinations} PINs, {minutes} minutes, {days} days")
 