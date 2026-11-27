# Software Bug Tracking System

project_name=input("Enter the project name: ")
bug_ID=input("Enter bug ID: ")
bug_description=input("Enter the bug description: ")

severity=int(input("Enter the bug severity score (1-5): "))

fixing_hours=float(input("Enter the estimated hours required to fix the bug: "))

hourly_rate=float(input("Enter the developer's hourly rate: "))

reproducible=input("The bug is reproducible?(Yes or No) ")

fixing_cost=fixing_hours * hourly_rate
testing_hours= 0.25 * fixing_hours

total_hours= fixing_hours + testing_hours
total_cost= total_hours * hourly_rate

# Comparison
is_critical= severity >=4
hour_exceeds= fixing_hours >8
cost_exceeds = total_cost > 1000
urgent_attention = is_critical and reproducible

#Use comparison operators to check wheather bug is critical
is_critical =  severity >= 4

# Check whether fixing requires more than 8 hours
requires_more_than_8_hours = total_hours > 8

# Check whether total cost exceeds $1,000
cost_exceeds_1000 = total_cost > 1000

# Check whether bug requires urgent attention
urgent_attention = is_critical and reproducible == "yes"

# Display using f-strings
# print("Bug Report")
# print(f"""Project Name: {project_name}
#         Bug ID: {bug_ID}
#         Bug Description: {bug_description}
#         Total fixing cost: {fixing_hours}
#         Testing hours: {testing_hours}
#         Total hours: {total_hours}
#         Total costs: {total_cost}
#         """)

print(f"Bug Report for {project_name}")
print(f"Bug ID: {bug_ID}")
print(f"Description: {bug_description}")
print(f"Severity: {severity}")
print(f"Estimated Time: {total_hours} hours")
print(f"Hourly Rate: ${hourly_rate}")
print(f"Estimated Cost: ${total_cost:.2f}")
print(f"Testing Time: {testing_hours} hours")
print(f"Total Time: {total_hours} hours")
print(f"Total Cost: ${total_cost:.2f}")
print(f"Is Critical: {is_critical}")
print(f"Requires More Than 8 Hours: {hour_exceeds}")
print(f"Cost Exceeds $1,000: {cost_exceeds}")
print(f"Requires Urgent Attention: {urgent_attention}")