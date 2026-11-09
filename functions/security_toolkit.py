# security_toolkit.py
# حقيبة أدوات أمنية لفحص المنافذ وكلمات المرور وتخمين أرقام الـ PIN

MIN_LENGTH = 8

def border(width):
    """Print + then width + 2 dashes, then +"""
    print("+" + "-" * (width + 2) + "+")


def show_box(text):
    """Print text inside a box: border, | text |, border"""
    border(len(text))
    print(f"| {text} |")
    border(len(text))


def show_menu():
    """Print the title SECURITY TOOLKIT, then the four menu lines"""
    print("SECURITY TOOLKIT")
    print("1. Check a port")
    print("2. Check a password")
    print("3. PIN guessing time")
    print("q. Quit")


def port_range(port):
    """invalid if below 0 or above 65535, else system, user, or dynamic"""
    if port < 0 or port > 65535:
        return "invalid"
    elif port <= 1023:
        return "system"
    elif port <= 49151:
        return "user"
    else:
        return "dynamic"


def check_port():
    """Asks Port:, then shows Port <port>: <range> in a box"""
    p_input = int(input("Port: "))
    range_type = port_range(p_input)
    show_box(f"Port {p_input}: {range_type}")


def password_problem(password, username):
    """The FIRST problem: too short (at least 8), then same as the username"""
    if len(password) < MIN_LENGTH:
        return f"too short (at least {MIN_LENGTH})"
    elif password == username:
        return "same as the username"
    return ""


def check_password():
    """Asks Username: and Password:, shows Rejected: <problem> or Password accepted"""
    u_input = input("Username: ")
    p_input = input("Password: ")
    problem = password_problem(p_input, u_input)
    if problem:
        show_box(f"Rejected: {problem}")
    else:
        show_box("Password accepted")


def days_to_guess(digits, per_second):
    """Whole days to try every PIN: 10 ** digits // per_second // 86400"""
    combinations = 10 ** digits
    total_seconds = combinations // per_second
    days = total_seconds // 86400
    return days


def check_pin():
    """Asks PIN digits: and Guesses per second:, shows <digits> digits: <days> days"""
    digits = int(input("PIN digits: "))
    speed = int(input("Guesses per second: "))
    days = days_to_guess(digits, speed)
    show_box(f"{digits} digits: {days} days")


# البرنامج الرئيسي (Main Program Control Flow)
show_menu()
check_count = 0

while True:
    choice = input("Choice (1, 2, 3, or q): ")
    if choice == "1":
        check_port()
        check_count += 1
    elif choice == "2":
        check_password()
        check_count += 1
    elif choice == "3":
        check_pin()
        check_count += 1
    elif choice == "q":
        show_box(f"Checks done: {check_count}")
        break
    else:
        print("Unknown choice.")
