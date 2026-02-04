# # from collections import namedtuple

# # Student = namedtuple("Student", ["name", "age", "bahosi"])

# # students = [
# #     Student("Azizbek", 17, 85),
# #     Student("Alisher", 16, 12),
# #     Student("Dilshod", 17, 92),
# # ]

# # for student in students:
# #     if student.bahosi > 80:
# #         print(student.name, student.age, student.bahosi)

# #-------------------------------------------------------------

# # from collections import namedtuple

# # Product = namedtuple("Product", ["name", "price", "quntity"])

# # products = [
# #     Product("ruchka", 35000, 3),
# #     Product("daftar", 25000, 4),
# # ]


# # for product in products:
# #     if product.price * product.quntity > 100000:
# #         print(product.name, product.price, product.quntity)
# #     else:
# #         print("bunday tavar yok, bu tavar orzon")

# #-------------------------------------------------------------

# class ikki:
#     def __init__(self, start, stop, step):
#         self.start = start
#         self.stop = stop
#         self.step = step

#     def __iter__(self):
#         return self

#     def __next__(self):
#         current = self.start
#         if current > self.stop:
#             raise StopIteration
#         self.start += self.step
#         return current

# for num in ikki(2, 20, 2):
#     print(num)

# #-------------------------------------------------------------

# class Besh:
#     def __init__(self, data):
#         self.data = data
#         self.index = 0

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.index >= len(self.data):
#             raise StopIteration
#         value = self.data[self.index]
#         self.index += 1
#         if value > 5:
#             return value
#         else:
#             return self.__next__()

# numbers = [ 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# for num in Besh(numbers):
#     print(num)


# #-------------------------------------------------------------

# class ikki:
#     def __init__(self, data):
#         self.data = data
#         self.index = 1  

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.index >= len(self.data):
#             raise StopIteration
            
#         value = self.data[self.index]
#         self.index += 2  
#         return value

# numbers = [10, 20, 30, 40, 50]

# for num in ikki(numbers):
#     print(num)

# #-------------------------------------------------------------

# class PositiveIterator:
#     def __init__(self, data):
#         self.data = data
#         self.index = 0

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.index >= len(self.data):
#             raise StopIteration
        
#         value = self.data[self.index]
#         self.index += 1
        
#         if value > 0:
#             return value
        
#         else:
#             return self.__next__()

# numbers = [-5,-4,-3,-2,-1, 1, 2, 3, 4, 5]

# for num in PositiveIterator(numbers):
#     print(num)

# #-------------------------------------------------------------

# def numbers():
#     for i in range(1, 11):
#         yield i

# for num in numbers():
#     print(num)


# #-------------------------------------------------------------

# def numbers():
#     for i in range(2, 51, 2):
#         yield i

# for num in numbers():
#     print(num)

# #-------------------------------------------------------------

# a = int(input("son kiriting:" ))

# def kvadrat(a):
#     for i in range(a):
#         yield i ** 2


# for num in kvadrat(a + 1):
#     print(num)


# #-------------------------------------------------------------

# def sonlar():
#     for i in range(1, 101):
#         if i % 3 == 0 and i % 5 == 0:
#             yield i

# for son in sonlar():
#     print(son)


# #-------------------------------------------------------------

# def harflar(matn):
#     for harf in matn.lower():
#         if harf in "aeilou":
#             yield harf

# text = "Assalomu alaykum"
# for unli in harflar(text):
#     print(unli)

# #-------------------------------------------------------------

# def sonlar(royxat):
#     for son1 in royxat:
#         if son1 > 0:
#             yield son1


# son = [-5,-4,-3,-2,-1, 1, 2, 3, 4, 5]
# for a in sonlar(son):
#     print(a)

# #-------------------------------------------------------------