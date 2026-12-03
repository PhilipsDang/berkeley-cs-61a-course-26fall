# Q1
# rQ1esult = (lambda x: 2 * (lambda x: 3)(4) * x)(5)
# print(result)

#Q2
# def swipe(n):
#     """Print the digits of n, one per line, first backward then forward.

#     >>> swipe(2837)
#     7
#     3
#     8
#     2
#     8
#     3
#     7
#     """
#     if n < 10:
#         print(n)
#     else:
#         number, last, reverse_digit = n // 10, n % 10, 0
#         reverse_digit = reverse_digit * 10 + last
#         print(last)
#         swipe(number)
#         swipe(reverse_digit)

# Q3
# def is_prime(n):
#     """Returns True if n is a prime number and False otherwise.
#     >>> is_prime(2)
#     True
#     >>> is_prime(16)
#     False
#     >>> is_prime(521)
#     True
#     """
#     if n == 1:
#         return False
    
#     def test(k):
#         if n == k:
#             return True
#         elif n % k == 0:
#             return False
#         else:
#             return test(k + 1)
#     return test(2)