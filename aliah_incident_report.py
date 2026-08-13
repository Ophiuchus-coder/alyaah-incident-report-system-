print(" === STUDENT INCIDENT REPORT MANAGEMENT SYSTEM === ")
print("1. Submit a new report")
print("2. Review all submitted reports")
print("3. Update report status")
print("4. Count reports by status")
print("5. Exit")

user = input("Enter Your Choice: ")

print("=== SUBMIT NEW REPORT === ")
user = input("Enter reporter name: ")


def Student_Incident_Report_Management_System(Submit_New_Report, Review_all, Update_Report, Count_Report, Exit):
    if Submit_New_Report == "1":
        return ""
    elif Review_all == "2":
        return ""
    elif Update_Report == "3":
        return ""
    elif Count_Report == "4":
        return ""
    elif Exit == "5":
        return ""
    else:
        return "Exit"
    
print("=== SUBMIT NEW REPORT === ")
user = input("Enter reporter name: ")


students_allowed = 0

while True:
    Report = input("Enter your choice(Enter 'exit' to stop.): ").strip()

    if Report.lower() == "exit":
        break

while True:
    Report = input("Enter reporter name (Enter 'exit' to stop.): ").strip()

    if Report.lower() == "exit":
        break


