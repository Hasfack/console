# class Add():
#     def numbers(self,*args):
#         total =sum(args)
#         print('sum is',total)
# d= Add()
# d.numbers(2,4,5,6,7,3)
#
# class person():
#     def library(self,**kwargs):
#         for key,value in kwargs.items():
#             print(f"{key}={value}")
# p=person()
# p.library()
# p.library(name="hasfack",age=20)
# p.library(city="mettupalayam",dpd="bsc")

#opereter overloding
# class book:
#     def __init__(self,pages):
#         self.pages=pages
#     def __ne__(self,other):
#             return self.pages != other.pages
# b1= book(500)
# b2= book(700)
# print(b1!=b2)

# 6.Abtraction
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
# def sample




