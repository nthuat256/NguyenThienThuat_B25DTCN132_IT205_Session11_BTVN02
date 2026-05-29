# Dictionary gồm 4 key:"employee_id","full_name","department","status"
# Vì dictionary truy cập dữ liệu bằng key, không phải bằng index.
# Dictionary chỉ truy cập dữ liệu thông qua key.
# employee_id = employee["employee_id"]
# Vì dictionary không có key "name".
# Key đúng trong dữ liệu là "full_name".
# "employee_status" không tồn tại trong dictionary ban đầu.

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]

full_name = employee["full_name"]

employee["status"] = "official"

employee["base_salary"] = 15000000

del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)