from abc import ABC, abstractmethod


class BaseVehicle(ABC):
    def __init__(self, license_plate):
        self.license_plate = license_plate
        self.__odometer = 0

    @property
    def odometer(self):
        return self.__odometer

    @abstractmethod
    def calculate_efficiency(self):
        pass

    def drive(self, distance):
        if distance <= 0:
            raise ValueError("Quãng đường phải > 0")
        self.__odometer += distance

    def __lt__(self, other):
        return self.odometer < other.odometer

    @staticmethod
    def validate_license_plate(plate):
        return isinstance(plate, str) and len(plate) == 9 and plate.startswith("29")


class AutonomousFeature:
    def calculate_efficiency(self):
        return 95.0


class ElectricBus(BaseVehicle):
    def calculate_efficiency(self):
        result = 100 - (self.odometer * 0.005)
        return result if result >= 50 else 50.0


class RoboBus(ElectricBus, AutonomousFeature):
    def calculate_efficiency(self):
        eff1 = ElectricBus.calculate_efficiency(self)
        eff2 = AutonomousFeature.calculate_efficiency(self)
        return (eff1 + eff2) / 2


def print_mro():
    mro_list = [cls.__name__ for cls in RoboBus.__mro__]
    print("[MRO Architecture]: " + " -> ".join(mro_list))


def main():
    current_vehicle = None

    while True:
        print("\n===== SMART TRANSIT MENU =====")
        print("1. Khởi tạo & Đăng ký xe RoboBus mới")
        print("2. Giả lập vận hành & Kiểm tra hiệu suất")

        choice = input("Chọn chức năng (1-2): ")

        if choice == "1":
            while True:
                print("\n--- KHỞI TẠO XE LAI ROBOBUS ---")
                plate = input("Nhập biển số xe (9 ký tự, bắt đầu bằng 29): ")

                if BaseVehicle.validate_license_plate(plate):
                    current_vehicle = RoboBus(plate)
                    print("\n[Thành công]: khởi tạo phương tiện RoboBus thành công!")
                    print_mro()
                    break
                else:
                    print("[Lỗi]: Biển số không hợp lệ! Vui lòng nhập lại.")

        elif choice == "2":
            if current_vehicle is None:
                print("[Lỗi]: Chưa có xe, hãy tạo trước!")
                continue

            try:
                print("\n--- GIẢ LẬP VẬN HÀNH PHƯƠNG TIỆN ---")
                distance = float(input("Nhập số km di chuyển mới phát sinh: "))

                current_vehicle.drive(distance)
                efficiency = current_vehicle.calculate_efficiency()

                print("\n[Thành công]: Cập nhật lộ trình xe chạy thành công.")
                print(
                    f"Tổng quãng đường tích lũy (Odometer): {current_vehicle.odometer:.1f} km"
                )
                print(f"Hiệu suất tiêu thụ năng lượng tích hợp: {efficiency:.1f}%")

            except ValueError as e:
                print(f"[Lỗi]: {e}")

        else:
            print("[Lỗi]: Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
