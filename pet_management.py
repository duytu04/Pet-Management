# Lớp cha Pet
class Pet:
    def __init__(self, name, age):
        self.__name = name   # thuộc tính private
        self.__age = age     # thuộc tính private

    # Getter cho name
    def get_name(self):
        return self.__name

    # Setter cho name
    def set_name(self, name):
        self.__name = name

    # Getter cho age
    def get_age(self):
        return self.__age

    # Setter cho age
    def set_age(self, age):
        if age >= 0:  # kiểm tra hợp lệ
            self.__age = age
        else:
            print("Tuổi không hợp lệ!")

    # Phương thức ảo
    def speak(self):
        print("This pet makes a sound.")


# Lớp Dog kế thừa Pet
class Dog(Pet):
    def __init__(self, name, age, breed="Unknown"):
        super().__init__(name, age)
        self.breed = breed  # thêm thuộc tính riêng cho Dog

    # Ghi đè phương thức speak()
    def speak(self):
        print("Woof! Woof!")


# Lớp Cat kế thừa Pet
class Cat(Pet):
    def __init__(self, name, age, color="Unknown"):
        super().__init__(name, age)
        self.color = color  # thêm thuộc tính riêng cho Cat

    # Ghi đè phương thức speak()
    def speak(self):
        print("Meow! Meow!")


# Hàm main để test
def main():
    pets = []

    n = int(input("Bạn muốn nhập bao nhiêu thú cưng? "))

    for i in range(n):
        print(f"\n--- Nhập thú cưng thứ {i+1} ---")
        loai = input("Loại (dog/cat): ").strip().lower()
        name = input("Tên: ")
        age = int(input("Tuổi: "))

        if loai == "dog":
            breed = input("Giống loài: ")
            pet = Dog(name, age, breed)
        elif loai == "cat":
            color = input("Màu sắc: ")
            pet = Cat(name, age, color)
        else:
            print("Loại không hợp lệ! Bỏ qua.")
            continue

        pets.append(pet)

    # Vòng lặp gọi speak() (thể hiện Polymorphism)
    print("\n--- Danh sách thú cưng ---")
    for pet in pets:
        print(f"{pet.get_name()} ({pet.get_age()} tuổi): ", end="")
        pet.speak()


if __name__ == "__main__":
    main()

