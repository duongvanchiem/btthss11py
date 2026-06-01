"""
        HỆ THỐNG QUẢN LÝ GIỎ HÀNG AMAZON
INPUT:
    + cho dữ liệu giỏ hàng : list[]
    [
        (),
        (),
        ()
    ]
    + từng sản phẩm có các thuộc tính
        + id sản phẩm
        + tên sản phẩm
        + số lượng sản phẩm
        + đơn giá 1 sản phẩm
OUTPUT: kết quả
    1. Xem chi tiết giỏ hàng
        + Xem thông tin từng sản phẩm trong giỏ hàng
    2. Thêm sản phẩm vào giỏ hàng
        + Nhập mã sản phẩm:
        TH1: mã sản phẩm đã tồn tại: thì nhập số lượng để cộng dồn 
        (kiểm tra người dùng số, số âm)
        TH2: mã sản phẩm không tồn tại:
            cho nhập tên, số lượng, giá, (kiểm tra số lượng, giá: thỏa mãn điều kiện không âm...)
    3. Cập nhật số lượng sản phẩm 
        -Nhập mã sản phẩm cần cập nhật
            + Nếu đã tồn tại thì nhập số lượng mới: kiểm tra dữ liệu rồi cập nhật
            + Nếu không tồn tại thì không báo
    4. Xóa sản phẩm trong giỏ hàng
        -Nhập mã sản phẩm cần xóa 
           + Kiểm tra mới sản phẩm có tồn tại hay không 
                TH1: Nếu có thì xóa: theo index hoặc giá trị 
                TH2: 

"""
""" 
Các thao tác làm việc với dictionnary: CRUD
1. CREATE
     thêm các key và value
     C1: dictionnary ["tên key"]= "giá trị"
     C2: dùng hàm update
         tên dictionary.update({"tên key":"giá trị"})
     C3: dùng setdefault
2. READ : hiển thị 
3. UPDATE : cập nhật
4. DELETE : xóa
    + dùng pop(tên key) : nếu key không tồn tại thì chương trình báo bug
    + dùng del dictionnary_name["key_name"]  ( sẽ không trả về giá trị, nếu key không tồn
    tại chương trình báo bug)
    + pop (tên key, None) : nếu không có chương trình không báo bug


 """
product ={}
product["product_name"]= "iphone 16"
product.update({"product_id":"SP01"})
product.setdefault("price",32000000)

# print("thông tin sản phẩm", product)

for key in product:
    print("key", key)
for abc in product:
    print("value",abc)
# hiển thị tên key (thuộc tính)
for key_name  in product.keys():
    print("tên key:", key_name)
#  hiển thị value ( giá trị)
for value in product.values():
    print("giá trị từng key:", value)
#  lấy cả key và value
for key,value in product.items():
    print(f"tên key : {key} _ giá trị: {value}")

#  cập nhật giá trị của key 
product["price"] =31000000
product["quantily"] =5
print("sản phẩm sau khi cập nhật", product)
#  cập nhật key
#  bỏ key cũ đi , thêm key mới vào
#  xóa key

result= product.pop("quantily")
print("giá trị vừa xóa", result)
 
# del product["product_name"]
product.pop("price",None)
print("thông tin sản phẩm sau khi xóa", product)   