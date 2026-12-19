import csv

with open("task_alpa_2bhk_daily.csv", "r") as file:
    data = csv.DictReader(file)

    for row in data:
        day = row["day"]
        spend = float(row["spend_inr"])
        qualified = int(row["qualified_leads"])
        pending = int(row["pending_leads"])

        if qualified > 0:
            cpql = spend / qualified

            if cpql > 3000:
                print(f"Day {day}: High CPQL - Rs.{cpql:.2f}")

        if pending > 0:
            print(f"Day {day}: {pending} leads pending review")