employee = {"emp_id":101,"emp_name":"saksham","emp_dept":"IT","emp_sal":23000,"emp_exp":"4 yrs"}
# add neww key value pair
employee ["emp_join"] = 2025
print(employee)
print(employee["emp_dept"])

for key in employee:
    print(key)
for value in employee.values():
    print(value)