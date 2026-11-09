# fix_the_functions.py
# ملف مصحح يحتوي على تعليقات توضح أخطاء وقت التشغيل والأخطاء الدلالية

def print_header():
    """Display the report header."""
    print("=" * 30)
    print("LOGIN REPORT")
    print("=" * 30)


def lock_minutes(failed, minutes=15):
    """Return failed * minutes if failed >= 3, else 0."""
    if failed >= 3:
        total = failed * minutes
        return total
    # semantic error fix: تعديل الإزاحة لتكون خارج الـ if
    return 0


def login_line(username, failed):
    """Return one line of the report."""
    minutes = lock_minutes(failed)
    return f"{username}: {failed} failed, locked {minutes} min"


# runtime error fix: نقل استدعاء الهيدر ليكون بعد تعريف الدالة
print_header()

# runtime error fix: تعديل الاسم من user إلى username المطابق للمدخلات
print(login_line(username="sara", failed=4))

# semantic error fix: إضافة دالة print لإظهار مخرجات الدالة على الترمينال
print(login_line("omar", 1))
