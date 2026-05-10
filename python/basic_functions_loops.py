# Python Practice Notes: Basic Functions, Loops, Lists, and Dictionaries


# 1. Given a list of jobs, return only failed jobs.

def filter_failed_jobs(jobs):
    failed_jobs = []

    for job in jobs:
        if job["status"] == "FAILED":
            failed_jobs.append(job)

    return failed_jobs


jobs = [
    {"name": "Glue Job 1", "status": "SUCCESS"},
    {"name": "Glue Job 2", "status": "FAILED"},
    {"name": "Glue Job 3", "status": "FAILED"}
]

print("Failed jobs:")
print(filter_failed_jobs(jobs))


# 2. Given a list of numbers, return the average.

def calculate_average(numbers):
    total = 0

    for number in numbers:
        total += number

    return total / len(numbers)


print("\nAverage:")
print(calculate_average([10, 20, 30]))


# 3. Given a price and tax rate, calculate total.

def calculate_total(price, tax_rate):
    tax_amount = price * tax_rate
    total = price + tax_amount

    return round(total, 2)


print("\nTotal cost:")
print(calculate_total(149.99, 0.08))


# 4. Count how many flights are delayed.

def count_delayed_flights(flights):
    delayed_count = 0

    for flight in flights:
        if flight["status"] == "DELAYED":
            delayed_count += 1

    return delayed_count


flights = [
    {"flight_number": "WN100", "status": "ON_TIME"},
    {"flight_number": "WN200", "status": "DELAYED"},
    {"flight_number": "WN300", "status": "DELAYED"}
]

print("\nDelayed flight count:")
print(count_delayed_flights(flights))


# 5. Loop through records and print only active users.

def print_active_users(users):
    for user in users:
        if user["active"] == True:
            print(user["name"])


users = [
    {"name": "Jenny", "active": True},
    {"name": "Alex", "active": False},
    {"name": "Sam", "active": True}
]

print("\nActive users:")
print_active_users(users)