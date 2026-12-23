employee_name = input("Enter employee name: ").strip()
attendance = float(input("Enter attendance percentage: "))
task_completion = float(input("Enter task completion percentage: "))
performance_score = float(input("Enter performance score (out of 100): "))

overall_score = attendance * 0.3 + task_completion * 0.4 + performance_score * 0.3

if overall_score >= 85:
    rating = "Excellent"
elif overall_score >= 70:
    rating = "Good"
elif overall_score >= 50:
    rating = "Average"
else:
    rating = "Needs Improvement"

print("\nEmployee Performance Report")
print(f"Name: {employee_name}")
print(f"Attendance: {attendance:.2f}%")
print(f"Task completion: {task_completion:.2f}%")
print(f"Performance score: {performance_score:.2f}")
print(f"Overall score: {overall_score:.2f}")
print(f"Rating: {rating}")
