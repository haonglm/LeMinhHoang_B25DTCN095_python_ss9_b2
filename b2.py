# Trước đó danh sách là: ["GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"], Sau khi chèn "GE100-FAST" vào đầu (index 0), toàn bộ phần tử cũ bị dịch sang phải 1 vị trí
# Danh sách trở thành: ["GE100-FAST", "GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"].
# nó update nhầm bởi vì khi chèn GE100-FAST vào đầu thì tất cả những cái khác bị đẩy sang phải mỗi cái 1 index do đó nó update lên GE101,Sau khi chèn "GE100-FAST", "GE102-WRONG" nằm ở index 2
# remove là xóa theo giá trị, truyền 3 vào sẽ sai, chuẩn xác thì phải viết: express_orders.remove("GE103-CANCEL")
# pop() khi không truyền gì mặc định là xóa phần tử cuối list, muốn lấy phần tử đầu phải viết current_order = express_orders.pop(0)

express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

express_orders.append("GE104")

express_orders.insert(0, "GE100-FAST")

express_orders[2] = "GE102-UPDATED"

express_orders.remove("GE103-CANCEL")

current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)