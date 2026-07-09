import os
import json
from datetime import datetime

from config import REPORT_FOLDER


# ==========================================
# Show Ranking
# ==========================================

def show_ranking(results):

    successful = [
        item
        for item in results
        if item["time"] is not None
    ]

    successful = sorted(
        successful,
        key=lambda x: x["time"]
    )

    print("\nMirror Ranking")
    print("=" * 60)

    for i, item in enumerate(successful, start=1):

        print(f"{i}. {item['mirror']}")
        print(f"   Response Time : {item['time']:.2f} ms")
        print(f"   Status        : {item['status']}")
        print()

    failed = [
        item
        for item in results
        if item["time"] is None
    ]

    if failed:

        print("\nFailed Mirrors")
        print("=" * 60)

        for item in failed:

            print(item["mirror"])
            print(f"Status : {item['status']}")
            print(f"Error  : {item['error']}")
            print()


# ==========================================
# Save Report
# ==========================================

def save_report(results, best):

    os.makedirs(REPORT_FOLDER, exist_ok=True)

    filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    txt_path = f"{REPORT_FOLDER}/report_{filename}.txt"
    json_path = f"{REPORT_FOLDER}/report_{filename}.json"

    # ---------- TXT ----------

    with open(txt_path, "w", encoding="utf-8") as file:

        file.write("Mirror Monitor Report\n")
        file.write("=" * 60 + "\n\n")

        successful = sorted(
            [item for item in results if item["time"] is not None],
            key=lambda x: x["time"]
        )

        file.write("Mirror Ranking\n")
        file.write("-" * 60 + "\n")

        for i, item in enumerate(successful, start=1):

            file.write(
                f"{i}. {item['mirror']} ---> {item['time']:.2f} ms\n"
            )

        failed = [
            item
            for item in results
            if item["time"] is None
        ]

        if failed:

            file.write("\nFailed Mirrors\n")
            file.write("-" * 60 + "\n")

            for item in failed:

                file.write(f"{item['mirror']}\n")
                file.write(f"Status : {item['status']}\n")
                file.write(f"Error  : {item['error']}\n\n")

        if best:

            file.write("\nBest Mirror\n")
            file.write("-" * 60 + "\n")
            file.write(best["mirror"] + "\n")
            file.write(f"{best['time']:.2f} ms\n")

    # ---------- JSON ----------

    report_data = {
        "generated_at": datetime.now().isoformat(),
        "best_mirror": best,
        "results": results
    }

    with open(json_path, "w", encoding="utf-8") as file:

        json.dump(
            report_data,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nReports saved successfully.")
    print(txt_path)
    print(json_path)