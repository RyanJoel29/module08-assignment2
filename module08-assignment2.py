# Module 8 Assignment: Data Lookup with Dictionaries & Basic Aggregation
# GlobalTech Solutions Customer Management System

# Welcome message
print("=" * 60)
print("GLOBALTECH SOLUTIONS - CUSTOMER MANAGEMENT SYSTEM")
print("=" * 60)

# TODO 1: Create a dictionary of service categories and hourly rates
# Store in variable: services
# Example: services = {"Web Development": 150, "Data Analysis": 175, ...}
# Include at least 5 different services
services = {
    "Buisiness Management": 200,
    "Customer Service": 100,
    "IT Support": 150,
    "Resident Typer": 250,
    "Coffee Getter": 350,
    }
# TODO 2: Create customer dictionaries
# Each customer should have: company_name, contact_person, email, phone
# Create at least 4 customer dictionaries
# Example: customer1 = {"company_name": "ABC Corp", "contact_person": "John Smith", ...}
customer1 = {"company_name": "LexCorp", "contact_person": "Lex Luthor", "email": "luthorlex345@hotmail.com", "phone": "487-687-9483"}
customer2 = {"company_name": "Wayne Enterprises", "contact_person": "Bruce Wayne", "email": "wayneisdabest@yahoo.com", "phone": "423-653-8375"}
customer3 = {"company_name": "Daily Planet", "contact_person": "Clark Kent", "email": "clarkisnotsuperman@gmail.com", "phone": "487-934-9281"}
customer4 = {"company_name": "S.T.A.R. Labs", "contact_person": "Bartholomew Allen", "email": "inaflash@outlook.com", "phone": "398-294-9091"}
# TODO 3: Create a master customers dictionary
# Store in variable: customers
# Use customer IDs as keys and customer dictionaries as values
# Example: customers = {"C001": customer1, "C002": customer2, ...}
customers = {"C-001": customer1, "C-002": customer2, "C-003": customer3, "C-004": customer4}
# TODO 4: Display all customers
print("\nAll Customers:")
print("-" * 60)
# Add your code here to display all customer information
print(customers)
# TODO 5: Look up specific customers
# Use dictionary access to:
# - Get and display customer C002's information (store in c002_info)
# - Get and display customer C003's contact person (store in c003_contact)
# - Try to get customer C999 (doesn't exist) using .get() with a default message (store in c999_info)
print("\n\nCustomer Lookups:")
print("-" * 60)
# Add your code here
c002_info = customers["C-002"]
c003_contact = customers["C-003"]["contact_person"]
c999_info = customers.get("C-999", "Customer Does Not Exist")
print(c002_info, c003_contact, c999_info)
# TODO 6: Update customer information
# - Change customer C001's phone number
# - Add a new field "industry" to customer C002
# - Display the updated customer information

print("\n\nUpdating Customer Information:")
print("-" * 60)
# Add your code here
customers["C-001"]["phone"] = "487-982-9098"
customers["C-002"]["industry"] = "Super Villain"
print("C-001", "phone", "C-002", "industry")
# TODO 7: Create project dictionaries for each customer
project1 = {"name": "Website Upgrade", "service": "IT Support", "hours": 40, "budget": 8000}
project2 = {"name": "Customer Portal", "service": "Buisiness Management", "hours": 30, "budget": 9000}

project3 = {"name": "Security Audit", "service": "IT Support", "hours": 25, "budget": 5000}

project4 = {"name": "Content Typing", "service": "Resident Typer", "hours": 20, "budget": 4000}

project5 = {"name": "Office Support", "service": "Customer Service", "hours": 35, "budget": 3500}

projects = {
    "C-001": [project1, project2],
    "C-002": [project3],
    "C-003": [project4],
    "C-004": [project5]
}

for cid, plist in projects.items():
    print(cid, plist)


# TODO 8: Calculate project costs
for cid, plist in projects.items():
    for proj in plist:
        rate = services.get(proj["service"], 0)
        cost = rate * proj["hours"]
        print(proj["name"], "| Service:", proj["service"], "| Cost:", cost)


# TODO 9: Customer statistics using dictionary methods
print("Customer IDs:", list(customers.keys()))

companies = [c["company_name"] for c in customers.values()]
print("Customer Companies:", companies)

print("Total Customers:", len(customers))


# TODO 10: Service usage analysis
service_counts = {}

for plist in projects.values():
    for proj in plist:
        service = proj["service"]
        service_counts[service] = service_counts.get(service, 0) + 1

print(service_counts)


# TODO 11: Financial aggregations
all_hours = []
all_budgets = []

for plist in projects.values():
    for proj in plist:
        all_hours.append(proj["hours"])
        all_budgets.append(proj["budget"])

total_hours = sum(all_hours)
total_budget = sum(all_budgets)
avg_budget = total_budget / len(all_budgets)

max_budget = max(all_budgets)
min_budget = min(all_budgets)

print("Total Hours:", total_hours)
print("Total Budget:", total_budget)
print("Average Budget:", avg_budget)
print("Max Budget:", max_budget)
print("Min Budget:", min_budget)


# TODO 12: Customer summary report
for cid, customer in customers.items():
    cust_projects = projects.get(cid, [])
    total_hours = sum(p["hours"] for p in cust_projects)
    total_budget = sum(p["budget"] for p in cust_projects)

    print("\nCustomer ID:", cid)
    print("Company:", customer["company_name"])
    print("Projects:", len(cust_projects))
    print("Total Hours:", total_hours)
    print("Total Budget:", total_budget)


# TODO 13: Rate adjustments using dictionary comprehension
adjusted_rates = {service: rate * 1.10 for service, rate in services.items()}
print(adjusted_rates)


# TODO 14: Filter customers using dictionary comprehension
active_customers = {cid: customers[cid] for cid in customers if cid in projects and len(projects[cid]) > 0}
print(active_customers)


# TODO 15: Project summaries using dictionary comprehension
customer_budgets = {cid: sum(p["budget"] for p in plist) for cid, plist in projects.items()}
print(customer_budgets)


# TODO 16: Service pricing tiers using dictionary comprehension
service_tiers = {
    service: ("Premium" if rate >= 200 else "Standard" if rate >= 100 else "Basic")
    for service, rate in services.items()
}

print(service_tiers)


# TODO 17: Customer validation function
def validate_customer(customer_dict):
    required = ["company_name", "contact_person", "email", "phone"]

    for field in required:
        if field not in customer_dict:
            return False
    return True


for cid, customer in customers.items():
    print(cid, "Valid:", validate_customer(customer))


# TODO 18: Project status tracking
statuses = ["active", "completed", "pending"]
status_counts = {"active": 0, "completed": 0, "pending": 0}

i = 0
for plist in projects.values():
    for proj in plist:
        status = statuses[i % 3]
        proj["status"] = status
        status_counts[status] += 1
        i += 1

print(status_counts)


# TODO 19: Budget analysis function
def analyze_customer_budgets(projects_dict):

    results = {}

    for cid, plist in projects_dict.items():

        total = 0
        count = len(plist)

        for proj in plist:
            total += proj["budget"]

        average = total / count if count > 0 else 0

        results[cid] = {
            "total": total,
            "average": average,
            "count": count
        }

    return results


budget_stats = analyze_customer_budgets(projects)
print(budget_stats)


# TODO 20: Service recommendation system
def recommend_services(customer_id, customers, projects, services):

    used_services = set()

    for proj in projects.get(customer_id, []):
        used_services.add(proj["service"])

    recommendations = []

    for service in services:
        if service not in used_services:
            recommendations.append(service)

    return recommendations


for cid in customers:
    recs = recommend_services(cid, customers, projects, services)
    print(cid, "Recommended Services:", recs)