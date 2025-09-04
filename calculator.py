"""
TASK: Create a Calculator class.

Requirements:
1. The class should allow basic operations: add, subtract, multiply, divide.
2. Each operation should be a separate method.
3. Handle division by zero gracefully.
4. Allow both integers and floats.

Example Usage:
    calc = Calculator()
    print(calc.add(5, 3))        # 8
    print(calc.divide(10, 0))    # "Error: Division by zero"
"""

class Calculate:
     def add(self, num1, num2):
          total = num1 + num2
          return total


     def sub(self, num1, num2):
          total = num1 - num2
          return total


     def multiply(self, num1, num2):
          product= num1 * num2
          return product


     def divi(self, num1, num2):
          if num1 == 0 or num2 == 0:
               return "Zero division error"
          else:
               div = num1 / num2
               return div

arthmetic= Calculate()

print(arthmetic.divi(2,0))
