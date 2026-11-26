class Book:
    def __init__(self, title, author, is_borrowed = 0):
        self.title = title
        self.author = author
        self._is_borrowed = is_borrowed
        self.lishsu = []

    @property
    def is_borrowed(self):
        return self._is_borrowed

    def borrow(self):
        if self._is_borrowed:
            return False
        else:
            self._is_borrowed = True
            self.lishsu.append("borrow")
            return True
        
    def return_book(self):
        if self._is_borrowed:
            self._is_borrowed = False
            self.lishsu.append("return")
            return True
        else:
            return False

    def describe(self):
        return f"{self.title} - {self.author}"


a = Book("Python cơ bản", "Linh")
b = Book("Git thực hành", "Hà")


print("Bai 1:")
print(a.describe())
print(b.describe())
print("Bai 2 - Bai 3:")
print(a.borrow())
print(a.borrow())
print(b.is_borrowed)
print(a.return_book())
print(a.is_borrowed)
print(a.return_book())

print("Lich su a: " , a.lishsu)
print("Lish su b: " , b.lishsu)
