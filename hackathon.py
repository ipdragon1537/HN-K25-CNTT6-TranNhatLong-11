product_manager = [
    {
        "id":"TS001",
        "name":"Máy tính Dell XPS 15",
        "room_manager":"Phòng Công nghệ",
        "price_start":35000000,
        "year_used":5,
        "year_out":2,
        "value_asset":21000000,
        "status":"Khấu hao nhanh"
    },
    {
        "id":"TS002",
        "name":"Máy tính LOQ Extensial",
        "room_manager":"Phòng Công nghệ",
        "price_start":32000000,
        "year_used":7,
        "year_out":8,
        "value_asset":27000000,
        "status":"Hết khấu hao "
    },
    {
        "id":"TS003",
        "name":"Máy tính Hp Victus 15",
        "room_manager":"Phòng Công nghệ",
        "price_start":38000000,
        "year_used":10,
        "year_out":2,
        "value_asset":21000000,
        "status":"Mới mua"
    }
]

def percent_out_status(year_out,year_used):
    percent_out = (int(year_out)/int(year_used)) * 100 
    if percent_out == 0:
        return "Mới mua"
    elif percent_out > 0 and percent_out <= 30:
        return "Ổn định"
    elif percent_out > 30 and percent_out < 100:
        return "Khấu hao nhanh"
    else:
        return "Hết khao nhanh(Chờ xử lý)"
    
def print_product(list):
    print("--- Danh sách sản phẩm ---")
    print(f"{"Mã TS":<5} | {"Tên tài sản":<25} | {"Người sử dụng":<20} | {"Nguyên giá":<20} | {"Năm hữu ích":<10} | {"Năm đã khấu hao":<20} | {"Giá trị còn lại":<20} | {"Trạng thái":<20} ")
    if not len(list):
        print("Danh sách rỗng")
    else:
        for index in list:
            print(f"{index['id']:<5} | {index['name']:<25} | {index['room_manager']:<20} | {index['price_start']:<20} | {index['year_used']:<10} | {index['year_out']:<20} | {index['value_asset']:<20} | {index['status']:<20} ")
def add_product(list):
    add_id = input("Nhập id mới: ")
    add_name_product = input("Nhập tên tài sản: ")
    add_name_used = input("Nhập phòng ban sử dụng: ")
    add_price_start = input("Nhập nguyên giá: ")
    add_year_start = input("Nhập số năm sử dụng: ")
    add_year_out = input("Nhập số năm đã khấu hao: ")
    price_avg = int(add_price_start) / int(add_year_start)
    price_out_avg = int(add_price_start) - (int(price_avg) * int(add_year_out))
    status_end = percent_out_status(add_year_start,add_year_out)
    new_product = {
        "id":add_id,
        "name":add_name_product,
        "room_manager":add_name_used,
        "price_start":add_price_start,
        "year_used":add_year_start,
        "year_out":add_year_out,
        "value_asset":price_out_avg,
        "status":status_end
    }
    list.append(new_product)
    print("thêm thành công")
def update_product(list):
    while True:
        id_update = input("Nhập id cần cập nhật: ")
        if not id_update:
            print("Id ko được rỗng!")
            continue
        is_none = None
        for index in list:
            if list['id'] == is_none:
                is_none = index
                break
        if not is_none:
            print("Id ko tồn tại")
            continue
        break
    if is_none:
        room_change = input("Nhập phòng ban: ")
        price_change = input("Nhập giá tiền mới: ")
        year_in_change = input("Nhập năm hữu ích: ")
        year_out_change = input("Nhập năm đã khuất hao: ")
        is_none['room_manager'] = room_change
        is_none['price_start'] = price_change
        is_none['year_used'] = year_in_change
        is_none['year_out'] = year_out_change
        is_none['value_asset'] = is_none['price_start'] - ((is_none['price_start'] / is_none['year_used']) * is_none['year_out'])
        is_none['status'] = percent_out_status(is_none['year_used'] / is_none['year_out'])
        print("Cập nhật thành công!")

def delete_product(list):
    while True:
        id_out = input("Nhập id cần xóa: ")
        if not id_out:
            print("Id ko được rỗng!")
            continue
        is_none = None
        for index in list:
            if index['id'] == id_out:
                is_none = index
                break
        if not is_none:
            print("Id ko tồn tại")
            continue
        break
    confirm = input("Bạn có chắc chắn muốn xóa ? ")
    if confirm == "Y" or confirm == "y":
        list.remove(is_none)
    elif confirm == "N" or confirm == "n":
        print("Ko xóa")
    else:
        print("Lựa chọn ko hợp lệ")
def status_state(list):
    count_on = 0
    count_khauhao = 0
    count_moi = 0
    count_hetkhau = 0
    for index in list:
        if index['status'] == "Mới mua":
            count_moi += 1
        elif index['status'] == "Ổn định":
            count_on += 1
        elif index['status'] == "Khấu hao nhanh":
            count_khauhao += 1
        elif index['status'] == "Hết khấu hao":
            count_hetkhau += 1
    print("Thống kê")
    print(f"Mới mua:{count_moi} | Ổn định:{count_on} | Khấu hao nhanh:{count_khauhao} | Hết khấu:{count_hetkhau}")
def find_by_id(list):
        while True:
            id_find = input("Nhập id cần tìm kiếm: ")
            if not id_find:
                print("id ko được rỗng")
                continue
            is_none = None
            for index in list:
                if index['id'] == id_find:
                    is_none = index
                    break
            if not is_none:
                print("Id ko tồn tại!")
                continue
            break
        if id_find in list:
            print(f"{index['id']:<5} | {index['name']:<25} | {index['room_manager']:<20} | {index['price_start']:<20} | {index['year_used']:<10} | {index['year_out']:<20} | {index['value_asset']:<20} | {index['status']:<20} ")
def find_by_name(list):
    while True:
            name_find = input("Nhập id cần tìm kiếm: ")
            if not name_find:
                print("id ko được rỗng")
                continue
            is_none = None
            for index in list:
                if index['id'] == name_find:
                    is_none = index
                    break
            if not is_none:
                print("Id ko tồn tại!")
                continue
            break
    if is_none in name_find:
            print(f"{index['id']:<5} | {index['name']:<25} | {index['room_manager']:<20} | {index['price_start']:<20} | {index['year_used']:<10} | {index['year_out']:<20} | {index['value_asset']:<20} | {index['status']:<20} ")

def find_product(list):
    while True:
        print("Lựa chọn")
        print("1.Tìm kiếm theo id")
        print("2.Tìm kiếm theo tên")
        choice_choose = input("Nhập lựa chọn: ")
        match choice_choose:
            case "1":
                find_by_id(list)
            case "2":
                find_by_name(list)
            case "3":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn ko hợp lệ")
def main():
    while True:
        print("--- Danh sách chức năng ---")
        print("1.Hiển thị danh sách")
        print("2.Khai báo tài sản mới")
        print("3.Cập nhật thời gian khấu hao")
        print("Xóa tài sản khỏi danh mục")
        print("5.Tìm kiếm tài sản")
        print("6.Thống kê trạng thái tài sản")
        print("7.Thoát chương trình")
        choice = input("Nhập lựa chọn: ")
        match choice:
            case "1":
                print_product(product_manager)
            case "2":
                add_product(product_manager)
            case "3":
                update_product(product_manager)
            case "4":
                delete_product(product_manager)
            case "5":
                find_product(product_manager)
            case "6":
                status_state(product_manager)
            case "7":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn ko hợp lệ! ")

main()
