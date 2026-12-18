import json
from math import floor
def parse_line(line):
    parts = line.rstrip("\r\n").split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    name = parts[0].strip()
    text = parts[1].strip()
    if not text.isdigit():
        raise ValueError("minutes must be a whole number")
    minutes = int(text)
    if minutes < 1 or minutes > 180:
        raise ValueError("minutes must be from 1 to 180")
    row_entry = (name, minutes)
    return row_entry
def bonus_points(minutes):
    return floor(minutes / 30)
def load_totals(filename):
    try:
        with open(filename) as f:
            totals_map = json.load(f)
        return totals_map
    except FileNotFoundError:
        return {}
assert parse_line("Javohir,45\n") == ("Javohir", 45)
assert parse_line(" Madina , 60 ") == ("Madina", 60)
assert bonus_points(75) == 2
assert bonus_points(60) == 2
assert bonus_points(29) == 0
assert load_totals("no_such_file.json") == {}
totals = load_totals("totals.json")
lines = []
found = True
try:
    with open("today.csv") as f:
        f.readline()  # skip header
        for line in f:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False
if found:
    accepted = 0
    rejected = 0
    today_minutes = 0
    errors = []
    for number, line in enumerate(lines, start=2):
        if line.strip() == "":
            continue
        try:
            member, minutes = parse_line(line)
            totals[member] = totals.get(member, 0) + minutes
            today_minutes += minutes
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {number}: {error}")

    with open("errors.txt", "w") as f:
        for message in errors:
            f.write(message + "\n")

    with open("totals.json", "w") as f:
        json.dump(totals, f, indent=2)

    with open("history.txt", "a") as f:
        f.write(f"{accepted} accepted, {rejected} rejected, {today_minutes} minutes\n")

    print(f"Accepted visits: {accepted}")
    print(f"Rejected visits: {rejected}")
    print(f"Minutes today: {today_minutes}")
    print(f"Bonus points earned: {bonus_points(today_minutes)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        for name, total in totals.items():
            print(f"  {name}: {total}")

        top_name = None
        top_minutes = -1
        for name, total in totals.items():
            if total > top_minutes:
                top_name = name
                top_minutes = total
        print(f"Top member: {top_name} ({top_minutes} minutes)")