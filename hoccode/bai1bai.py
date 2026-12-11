
gia_thit = 100
gia_rau = 50
gia_traicay = 80
gia_xaphong = 20
gia = [100, 50, 80, 20]
gio_hang = ["thit", "rau", "traicay", "xaphong"]

def tinh_tien(name, gio_hang):

    tong_tien = 0
    for item in gio_hang: 
        if item == "thit":
            tong_tien = tong_tien + gia_thit*0.5
        elif item == "rau":
            tong_tien = tong_tien + gia_rau*0.6
        elif item == "traicay":
            tong_tien = tong_tien + gia_traicay*0.7
        elif item == "xaphong":
            tong_tien = tong_tien + gia_xaphong
    
    return {
        "ho_ten": name,
        "tong_tien": tong_tien,
    }

thong_tin_khach_hang = tinh_tien("Nguyen Phuc Hoai", gio_hang)
print(thong_tin_khach_hang)

product = [
    {"id": 1, "name": "Áo thun", "stock": 10, "is_active": True},
    {"id": 2, "name": "Quần jean", "stock":0, "is_active": True},
    {"id": 3, "name": "Giày", "stock": 5, "is_active": False},
    {"id": 4, "name": "Nón", "stock": 3, "is_active": True}
]
def filter_available(products):
    available_product = []
    for product in products:
        if product["stock"] > 0 and product["is_active"] == True:
            available_product.append(product)
    return available_product
print("Danh sách còn sản phẩm:", filter_available(product))