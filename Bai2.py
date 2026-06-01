# transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu vì chuỗi có tính bất biến
# chuỗi giao dịch thực tế được phân tách bằng ký tự " "
# transaction.split("-") là sai vì yêu cầu tách tên, mã, số tiền, trạng thái
    # "-" tồn tại trong mã , vì vậy khi tách thì sẽ tách theo "-"
    # phải tách theo "|"
# Tách sai delimeter khiến dữ liệu bị sai lệch nghiêm trọng
    # Lúc này parts sẽ chứa 2 phần tử. 
        # parts[0] : chứa tên và 1 phần mã khóa học
        # parts[1] : chứa 1 phần mã kháo học , số tiền và trạng thái
        
# cần .strip() lại từng phần sau khi split() vì
    # các phần tử luôn có " "
    
# cần chuyển amount từ chuỗi sang số trước khi định dạng tiền :
    # Vì nếu không chuyển sang số thì không thể tính toán hoặc định dạng (thêm dấu phẩy, ký hiệu tiền tệ)
    
    
transaction = " hoàng nguyên | PY-001 | 5000000 | paid "
a =  transaction.strip()

parts =  transaction.split("|")
price = float(parts[2])
print("Tên : ",parts[0].strip().title())
print("Mã khóa học : ",parts[1].strip())
print(f"Số tiền : {price:,} VND")
print("Trạng thái : ",parts[3].upper())

