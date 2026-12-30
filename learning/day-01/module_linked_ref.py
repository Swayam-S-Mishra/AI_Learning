# The file was imported, not started directly, so its __name__ is "module_demo" and not "__main__".
import module_demo

print(module_demo.loan_to_income(300000, 600000))

# Two more ways to import:
import module_demo as md
print(md.loan_to_income(300000, 600000))

from module_demo import loan_to_income
print(loan_to_income(300000, 600000))


from module_demo import average
print(average(10, 20, 30))   # 20.0
print(average())             # None