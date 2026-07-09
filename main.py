import time
import schedule

from config import MIRRORS
from checker import check_mirrors, find_best_mirror
from reporter import show_ranking, save_report


# ==========================================
# Main Monitor Function
# ==========================================

def run_monitor():

    print("\n" + "=" * 60)
    print("Starting Mirror Monitor...")
    print("=" * 60)

    results = check_mirrors(MIRRORS)

    show_ranking(results)

    best = find_best_mirror(results)

    if best:

        print("=" * 60)
        print("🏆 Best Mirror")
        print(best["mirror"])
        print(f"Response Time : {best['time']:.2f} ms")

    else:

        print("\nNo available mirror found.")

    save_report(results, best)


# ==========================================
# Scheduler
# ==========================================

# برای تست:
# schedule.every(10).seconds.do(run_monitor)

# نسخه نهایی پروژه:
schedule.every(1).hours.do(run_monitor)


print("Mirror Monitor Started...")
print("Waiting for scheduled execution...")

# اولین اجرا
run_monitor()

