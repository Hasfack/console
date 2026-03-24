from calendar import error  # 6.Abtraction
# binding up of dataclasseshides internal details and shows its functionality
#
#
# Achieved by using
# Abstract clasess
#
# class that consists of one or more Abstract method
# Abstarct methods
# do not contain their implementation
# i.e)methods with declaration but not definition
#
#
# abc module--Abstract base class
# abc--to maintain a class as Abstract
# abc method
# syntax
# from abc import abc
# class class name(ABC)
# @Abstract method
#   def sample



# from abc import ABC,abstractmethod
# class payment(ABC):
#     @abstractmethod
#     def pay(self,amound):
#      pass
# class credit(payment):
#     def pay(self,amount):
#      print(f"paid {amount} using credit card")
#
# class UPI(payment):
#      def pay(self, amount):
#      print(f"paid {amount} using UPI")
#


# from abc import ABC,abstractmethod
#
#
# class Discount(ABC):
#     @abstractmethod
#     def apply(self,price):
#      pass
#
# #different discount stratrgies
# class NoDiscount(Discount):
#     def apply(self,price):
#      return price
#
#
# class PercentageDiscount(Discount):
#      def __init__(self,persent):
#       self.persent=persent
#      def apply(self,price):
#       return price -(price*self.persent/100)
#
#
#
# class FixedAmountDiscount(Discount):
#     def __int__(self,amount):
#         self.amount=amount
#
#
#     def apply(self,price):
#         return price-self.amount if price > self.amount else 0
# class product:
#         def __init__(self,name,price,discount:Discount):
#             self.name=name
#             self.price=price
#             self.discount=discount
#
#
#             def final_price(self):
#                 return self.discount.apply(self.price)
#
# p1=product("I PHONE 14 pro",55000,NoDiscount())
# p2=product("I watch",4000,FixedAmountDiscount(10))


1.
2.expect block -left you handle the error
3.else block - left you exeute code when there is no error
4.finnaly block- lets you excute code regardless of the result of the try and ecute blocks
5.raise keyword- is used to raise error







