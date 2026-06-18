"""
=========================================================
PHẦN 1. PHÂN TÍCH THIẾT KẾ HỆ THỐNG (SYSTEM DESIGN)
=========================================================

1. ABSTRACT BASE CLASS (ABC)

- Lớp Equipment đóng vai trò là lớp cha trừu tượng của toàn bộ
  hệ thống trang bị.
- Mọi loại vũ khí trong game đều phải kế thừa từ Equipment.
- Equipment định nghĩa chuẩn chung thông qua abstract method:

    calculate_total_damage()

- Nhờ @abstractmethod, Python sẽ không cho phép tạo đối tượng:

    Equipment()

- Điều này giúp ngăn chặn lỗi khi các lập trình viên tương lai
  tạo thêm lớp mới như Bow nhưng quên xây dựng công thức tính
  sát thương riêng.

Ví dụ sai:

    class Bow(Equipment):
        pass

    bow = Bow()

=> Python sẽ báo lỗi vì Bow chưa triển khai
   calculate_total_damage().


2. MULTIPLE INHERITANCE & MRO

MagicSword kế thừa:

    MagicSword(Weapon, MagicMixin)

Thứ tự MRO:

    MagicSword
        ↓
    Weapon
        ↓
    MagicMixin
        ↓
    Equipment
        ↓
    ABC
        ↓
    object

Để bảo đảm đối tượng MagicSword có đầy đủ thuộc tính của
Weapon và MagicMixin, hàm khởi tạo được viết như sau:

    Weapon.__init__(
        self,
        name,
        base_damage,
        upgrade_level
    )

    MagicMixin.__init__(
        self,
        magic_power
    )

Kết quả:

- name
- base_damage
- upgrade_level
- magic_power

đều được khởi tạo đầy đủ.


3. POLYMORPHISM

Trong chức năng xem kho vũ khí:

    for item in inventory:
        item.calculate_total_damage()

Biến item có thể là:

- Weapon
- MagicSword
- Các lớp mở rộng trong tương lai

Mặc dù cùng gọi:

    calculate_total_damage()

nhưng Python tự động thực thi phiên bản phù hợp với kiểu
đối tượng thực tế.

Ví dụ:

Weapon:
    damage = base_damage + upgrade_level * 10

MagicSword:
    damage = base_damage + upgrade_level * 10 + magic_power

Nhờ đó vòng lặp không cần dùng if/else để kiểm tra loại
vũ khí.


4. OPERATOR OVERLOADING - PSEUDOCODE CHO __add__

Mục tiêu:
Dung hợp hai trang bị và tạo ra Weapon mới.

Input:
    self  -> Weapon hiện tại
    other -> Equipment

Output:
    Weapon

Pseudocode:

FUNCTION __add__(other)

    IF other không phải Equipment
        RAISE TypeError

    new_name =
        "Fusion(" + self.name +
        " + " + other.name + ")"

    new_base_damage =
        self.base_damage +
        other.base_damage

    new_upgrade_level =
        self.upgrade_level +
        other.upgrade_level

    RETURN Weapon(
        new_name,
        new_base_damage,
        new_upgrade_level
    )

END FUNCTION

"""

from abc import ABC, abstractmethod


class Equipment(ABC):
    @abstractmethod
    def calculate_total_damage(self):
        pass


class Weapon(Equipment):
    def __init__(self, name, base_damage, upgrade_level=0):
        self.name = name.title()
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10)

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError(
                "Chỉ có thể dung hợp/so sánh giữa các trang bị!"
            )

        return (
            self.calculate_total_damage()
            > other.calculate_total_damage()
        )

    def __add__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError(
                "Chỉ có thể dung hợp/so sánh giữa các trang bị!"
            )

        new_name = f"Fusion({self.name} + {other.name})"

        new_base_damage = (
            self.base_damage + other.base_damage
        )

        new_upgrade_level = (
            self.upgrade_level + other.upgrade_level
        )

        return Weapon(
            new_name,
            new_base_damage,
            new_upgrade_level
        )


class MagicMixin:
    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print("Vũ khí phát sáng bằng ma thuật!")


class MagicSword(Weapon, MagicMixin):
    def __init__(
        self,
        name,
        base_damage,
        upgrade_level,
        magic_power
    ):
        Weapon.__init__(
            self,
            name,
            base_damage,
            upgrade_level
        )

        MagicMixin.__init__(
            self,
            magic_power
        )

    def calculate_total_damage(self):
        return (
            self.base_damage
            + (self.upgrade_level * 10)
            + self.magic_power
        )


inventory = []


def input_positive_number(message):
    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Giá trị phải lớn hơn 0!")
                continue

            return value

        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")


def show_inventory():
    print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")

    if len(inventory) == 0:
        print("Kho vũ khí hiện đang trống.")
        print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
        return

    print(
        f"{'STT':<5} | {'Tên vũ khí':<30} | "
        f"{'Loại':<12} | {'Cấp':<5} | {'Sát thương tổng'}"
    )

    print("-" * 90)

    index = 0

    while index < len(inventory):
        item = inventory[index]

        print(
            f"{index + 1:<5} | "
            f"{item.name:<30} | "
            f"{type(item).__name__:<12} | "
            f"{item.upgrade_level:<5} | "
            f"{item.calculate_total_damage()}"
        )

        index += 1


def create_weapon():
    print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")

    name = input("Nhập tên vũ khí: ")

    base_damage = input_positive_number(
        "Nhập sát thương gốc: "
    )

    upgrade_level = input_positive_number(
        "Nhập cấp cường hóa: "
    )

    weapon = Weapon(
        name,
        base_damage,
        upgrade_level
    )

    inventory.append(weapon)

    print("\n>> Rèn vũ khí vật lý thành công!")
    print(f"Tên vũ khí: {weapon.name}")
    print("Loại: Weapon")
    print(f"Cấp cường hóa: {weapon.upgrade_level}")
    print(
        f"Sát thương tổng: "
        f"{weapon.calculate_total_damage()}"
    )


def create_magic_sword():
    print("\n--- RÈN KIẾM MA THUẬT ---")

    name = input("Nhập tên kiếm ma thuật: ")

    base_damage = input_positive_number(
        "Nhập sát thương gốc: "
    )

    upgrade_level = input_positive_number(
        "Nhập cấp cường hóa: "
    )

    magic_power = input_positive_number(
        "Nhập sức mạnh phép thuật: "
    )

    sword = MagicSword(
        name,
        base_damage,
        upgrade_level,
        magic_power
    )

    inventory.append(sword)

    print("\n>> Rèn kiếm ma thuật thành công!")
    print(f"Tên vũ khí: {sword.name}")
    print("Loại: MagicSword")
    print(f"Cấp cường hóa: {sword.upgrade_level}")
    print(f"Sát thương gốc: {sword.base_damage}")
    print(
        f"Sức mạnh phép thuật: {sword.magic_power}"
    )
    print(
        f"Sát thương tổng: "
        f"{sword.calculate_total_damage()}"
    )


def compare_weapon():
    print("\n--- THẨM ĐỊNH VŨ KHÍ ---")

    if len(inventory) < 2:
        print(
            "Cần ít nhất 2 vũ khí trong kho để thẩm định!"
        )
        return

    weapon1 = inventory[0]
    weapon2 = inventory[1]

    print("Vũ khí thứ nhất:")
    print(
        f"{weapon1.name} | "
        f"Loại: {type(weapon1).__name__} | "
        f"Sát thương: "
        f"{weapon1.calculate_total_damage()}"
    )

    print("\nVũ khí thứ hai:")
    print(
        f"{weapon2.name} | "
        f"Loại: {type(weapon2).__name__} | "
        f"Sát thương: "
        f"{weapon2.calculate_total_damage()}"
    )

    try:
        if weapon1 > weapon2:
            print(
                f"\nKết quả: {weapon1.name} "
                f"mạnh hơn {weapon2.name}."
            )

        elif weapon2 > weapon1:
            print(
                f"\nKết quả: {weapon2.name} "
                f"mạnh hơn {weapon1.name}."
            )

        else:
            print(
                "\nKết quả: Hai vũ khí "
                "có sức mạnh ngang nhau."
            )

    except TypeError as error:
        print(error)


def fusion_weapon():
    print("\n--- DUNG HỢP VŨ KHÍ ---")

    if len(inventory) < 2:
        print(
            "Cần ít nhất 2 vũ khí trong kho để dung hợp!"
        )
        return

    weapon1 = inventory[0]
    weapon2 = inventory[1]

    print(
        "Đang dung hợp 2 vũ khí đầu tiên trong kho..."
    )

    print(
        f"\nVũ khí 1: {weapon1.name} | "
        f"Cấp: {weapon1.upgrade_level} | "
        f"Sát thương: {weapon1.base_damage}"
    )

    print(
        f"Vũ khí 2: {weapon2.name} | "
        f"Cấp: {weapon2.upgrade_level} | "
        f"Sát thương: {weapon2.base_damage}"
    )

    try:
        new_weapon = weapon1 + weapon2

        inventory.pop(1)
        inventory.pop(0)

        inventory.append(new_weapon)

        print("\n>> Dung hợp vũ khí thành công!")

        print(
            f"Đã xóa khỏi kho: {weapon1.name}"
        )

        print(
            f"Đã xóa khỏi kho: {weapon2.name}"
        )

        print(
            f"\nVũ khí mới: {new_weapon.name}"
        )

        print("Loại: Weapon")

        print(
            f"Cấp cường hóa: "
            f"{new_weapon.upgrade_level}"
        )

        print(
            f"Sát thương tổng: "
            f"{new_weapon.calculate_total_damage()}"
        )

    except TypeError as error:
        print(error)


def show_menu():
    print(
        """
===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================
1. Xem kho vũ khí & Sát thương tổng
2. Rèn Vũ khí Vật lý (Tạo Weapon)
3. Rèn Kiếm Ma Thuật (Tạo MagicSword)
4. Thẩm định vũ khí (So sánh lớn hơn)
5. Dung hợp vũ khí (Cộng dồn cấp độ)
6. Thoát game
======================================================
"""
    )


def main():
    while True:
        show_menu()

        choice = input(
            "Chọn chức năng (1-6): "
        )

        match choice:
            case "1":
                show_inventory()

            case "2":
                create_weapon()

            case "3":
                create_magic_sword()

            case "4":
                compare_weapon()

            case "5":
                fusion_weapon()

            case "6":
                print(
                    "Thoát Lò Rèn. Hẹn gặp lại Anh hùng!"
                )
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ!"
                )


main()