# REMIND: PHÂN TÍCH LỖI TOÀN VẸN DỮ LIỆU & LOGIC KHUYẾN MÃI (MEMBER CARD)

Tài liệu này ghi nhớ các lỗ hổng thiết kế và lỗi toàn vẹn dữ liệu (Data Integrity) trong mã nguồn cũ của class `MemberCard` (Hệ thống Rikkei Coffee) cùng giải pháp khắc phục chuẩn OOP trong Python.

---

## 1. Hậu quả của thuộc tính tự do (Public Attribute)
* **Hiện tượng:** Thuộc tính `points` được để ở dạng public, cho phép can thiệp trực tiếp từ bên ngoài bằng câu lệnh `card1.points = -50` hoặc gán một chuỗi `"một trăm"`.
* **Hệ quả:**
    * **Mất toàn vẹn dữ liệu:** Cơ sở dữ liệu sẽ lưu trữ các giá trị phi lý (điểm âm không có thực trong hệ thống tích lũy).
    * **Lỗi hệ thống (Crash):** Khi hệ thống thực hiện các phép toán cộng trừ điểm sau đó (`self.points += amount`), việc cộng một số với một chuỗi ký tự sẽ lập tức gây ra lỗi `TypeError` và làm sập ứng dụng POS.

## 2. Cơ chế kiểm duyệt dữ liệu bằng `@property` và `.setter`
* **Giải pháp:** Đóng gói thuộc tính điểm thành dạng private `__points` (Name Mangling) để ngăn chặn truy cập trực tiếp.
* **Cơ chế bộ lọc:**
    * **`@property` (Getter):** Tạo ra một thuộc tính chỉ đọc để các thành phần bên ngoài vẫn xem được số điểm hiện tại thông qua cú pháp tự nhiên `print(card.points)`.
    * **`@points.setter` (Setter):** Đóng vai trò như một "người gác cổng" (Validator). Khi thu ngân cố gắng gán giá trị mới (`card.points = new_value`), hàm setter sẽ tự động được kích hoạt để kiểm tra kiểu dữ liệu (`isinstance(value, int)`) và điều kiện logic (`value >= 0`). Nếu không thỏa mãn, hệ thống sẽ từ chối thay đổi và bảo vệ dữ liệu cũ.

## 3. Sự dư thừa của tham số `self` trong Hàm tiện ích
* **Sai lầm cũ:** Định nghĩa hàm kiểm tra điều kiện Voucher `is_eligible_for_voucher(self, bill_amount)` như một Instance Method (phương thức đối tượng).
* **Vấn đề thiết kế:** Hàm này hoàn toàn độc lập, chỉ sử dụng tham số truyền vào là `bill_amount` để so sánh với con số 200,000 VNĐ. Nó không cần đọc tên khách hàng, không cần xem số điểm (`self.__points`). Việc ép buộc phải có `self` khiến thu ngân không thể dùng hàm nếu không tạo ra một đối tượng thẻ "ảo", gây lãng phí tài nguyên bộ nhớ và sai lệch bản chất nghiệp vụ.

## 4. Giải pháp Hàm tiện ích độc lập với `@staticmethod`
* **Giải pháp:** Sử dụng Decorator `@staticmethod` và loại bỏ tham số `self`.
* **Đặc điểm:** Phương thức tĩnh không nhận bất kỳ tham số mặc định nào (`self` hay `cls`). Nó thuộc về không gian tên (namespace) của Class nhưng hoạt động hoàn toàn như một hàm độc lập.
* **So sánh nhanh với `@classmethod`:**
    * **`@staticmethod`:** Dùng cho hàm tiện ích (utility), không cần biết và không cần truy cập vào bất kỳ dữ liệu nào của Class hay Instance.
    * **`@classmethod`:** Nhận tham số `cls` làm đại diện cho Class, dùng khi cần thao tác với các thuộc tính chung của Class (Class Attributes) hoặc tạo các hàm khởi tạo thay thế (Alternative Constructors).

---
**GHI NHỚ CỐT LÕI KHI LẬP TRÌNH:**
- **Toàn vẹn dữ liệu:** Không bao giờ tin tưởng hoàn toàn vào dữ liệu nhập vào từ bên ngoài (User Input/Thu ngân nhập). Luôn sử dụng cặp `@property` và `@setter` để bọc các thuộc tính nhạy cảm cần ràng buộc logic.
- **Thiết kế phương thức:** Trước khi viết một hàm trong Class, hãy tự hỏi: *"Hàm này có cần thông tin gì từ các thuộc tính `self` không?"*. Nếu hoàn toàn không cần, đó phải là một `@staticmethod`.