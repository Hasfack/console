# def checkout():
#     try :
#         cart_total=3000
#         payment=int(input("Enter payment amount:"))
#
#         if payment <0:
#             raise ValueError("payment cannot be negative.")
#
#         elif payment < cart_total :
#            raise ValueError("insufficient payment.please pay full amount")
#
#         elif payment> 10000:
#          raise ValueError("payment limit exceeded! maximum 10000 allowed")
#     except ValueError as e:
#         print("Error:",e)
#
#     else:
#         change = payment - cart_total
#         print(f"payment successful.change returned: {change}")
#
#     finally:
#         print("thank you for shopping")
#
# checkout()
# users = {"hasfack":2302,"naveen":2025}
# try:
#     username= input("Enter user name:")
#     password = int (input("enter password:"))
#
#     if username not in users:
#         raise ValueError("user does not exist!")
#     if users[username] !=password:
#         raise ValueError("incorrect password")
# except ValueError as e:
#     print("login failed:",e)
# else:
#     print("login successful! welcome,",username)
# finally:
#     print("Authentication attempt complete.")
#

