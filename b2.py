import sys

class NetflixAccount:
    # 1. Class Attributes (Thuộc tính dùng chung toàn cầu)
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email: str):
        # 2. Instance Attributes
        self.email = email
        self.profiles = []  # Danh sách chứa tên các profile người xem
        
        # Khởi tạo các biến private bằng cơ chế Name Mangling (__)
        self.__password = ""
        self.__plan = "Basic"


    @property
    def password(self) -> str:
        """@property: Getter cho password nhằm ẩn thông tin nhạy cảm, chỉ hiển thị mặt nạ ký tự."""
        return "********"

    @password.setter
    def password(self, new_password: str):
        """@password.setter: Kiểm soát việc đổi mật khẩu, bẫy dữ liệu nếu độ dài < 6 ký tự."""
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self) -> str:
        """@property: Getter cho plan ở trạng thái Read-only, chặn gán trực tiếp plan từ bên ngoài."""
        return self.__plan


    @staticmethod
    def validate_email(email: str) -> bool:
        """@staticmethod: Kiểm tra định dạng email đầu vào độc lập, không cần dữ liệu instance."""
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit: int):
        """@classmethod: Cập nhật chính sách giới hạn profile áp dụng đồng bộ toàn hệ thống."""
        if new_limit < 1:
            print("Lỗi: Giới hạn số lượng profile tối thiểu phải là 1.")
            return False
        cls.max_profiles = new_limit
        print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành: {cls.max_profiles}")
        return True


    def add_profile(self, profile_name: str):
        """Thêm profile mới dựa theo giới hạn max_profiles hiện tại của Class."""
        # Tham chiếu trực tiếp đến thuộc tính lớp để luôn cập nhật chính sách mới nhất
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này.")
            return False
        
        cleaned_name = profile_name.strip()
        if not cleaned_name:
            print("Lỗi: Tên người xem không được để trống.")
            return False
            
        self.profiles.append(cleaned_name)
        print(f"Thêm người xem '{cleaned_name}' thành công!")
        return True

    def upgrade_plan(self, new_plan: str):
        """Phương thức duy nhất hợp lệ để gán lại giá trị cho biến private __plan."""
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan not in valid_plans:
            print(f"Lỗi: Gói cước không hợp lệ. Vui lòng chọn trong các gói: {', '.join(valid_plans)}")
            return False
        
        self.__plan = new_plan
        print(f"Tài khoản đã được chuyển đổi sang gói: {self.__plan}")
        return True

    def display_info(self):
        """Hiển thị toàn bộ thông tin chi tiết của tài khoản."""
        print(f"Nền tảng: {self.platform_name}")
        print(f"Email tài khoản: {self.email}")
        print(f"Mật khẩu: {self.password}")  # Gọi qua property để lấy chuỗi ẩn danh
        print(f"Gói cước hiện tại: {self.plan}")
        print(f"Danh sách Profile ({len(self.profiles)}/{NetflixAccount.max_profiles}): {self.profiles}")


def main():
    current_account = None

    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        print("===================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")
            email = input("Nhập Email: ").strip()
            
            # Bẫy 1: Kiểm tra email sai định dạng bằng Static Method
            if not NetflixAccount.validate_email(email):
                print("Lỗi: Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                continue
                
            password_input = input("Nhập Mật khẩu (tối thiểu 6 ký tự): ")
            
            try:
                # Khởi tạo instance mới
                temp_account = NetflixAccount(email=email)
                # Bẫy 2: Gán mật khẩu qua setter để kích hoạt check ngoại lệ ValueError
                temp_account.password = password_input
                
                # Đăng ký thành công, gán vào phiên làm việc hiện tại
                current_account = temp_account
                print("Đăng ký tài khoản Netflix mới thành công!")
            except ValueError as e:
                print(f"Lỗi bảo mật mật khẩu: {e}. Vui lòng thực hiện lại với mật khẩu dài hơn!")

        elif choice in ["2", "3", "4"]:
            # Bẫy 4: Ngăn chặn thao tác khi chưa đăng nhập hệ thống
            if current_account is None:
                print("\nVui lòng đăng ký tài khoản trước (Chức năng 1).")
                continue

            if choice == "2":
                print("\n--- THÔNG TIN TÀI KHOẢN ---")
                current_account.display_info()

            elif choice == "3":
                print("\n--- THÊM NGƯỜI XEM (ADD PROFILE) ---")
                name = input("Nhập tên Profile mới: ")
                current_account.add_profile(name)

            elif choice == "4":
                print("\n--- NÂNG CẤP GÓI CƯỚC ---")
                print("Các gói cước hiện hành: Basic, Standard, Premium")
                selected_plan = input("Nhập tên gói muốn chọn: ").strip().capitalize()
                current_account.upgrade_plan(selected_plan)

        elif choice == "5":
            print("\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX (ADMIN ONLY) ---")
            print(f"Giới hạn Profile hiện tại toàn cầu: {NetflixAccount.max_profiles}")
            try:
                new_limit = int(input("Nhập giới hạn số lượng Profile tối đa mới: ").strip())
                # Gọi Class Method để cập nhật chính sách chung
                NetflixAccount.update_max_profiles(new_limit)
            except ValueError:
                print("Lỗi: Vui lòng nhập vào một số nguyên hợp lệ.")

        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng dịch vụ của Netflix!")
            sys.exit()
            
        else:
            print("Lỗi: Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 6.")

if __name__ == "__main__":
    main()