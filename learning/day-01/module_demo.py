print("Loading module_demo")

def loan_to_income(loan, income):
    if income <= 0:
        return None
    return round(loan / income, 2)

if __name__ == "__main__":
    print("Testing:", loan_to_income(100000, 300000))


def average(*numbers):
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)

# A module is a single Python file with reusable code, such as functions. A package is a folder that groups related modules.