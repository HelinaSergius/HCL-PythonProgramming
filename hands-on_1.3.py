income=int(input("Enter your income:"))
credit_score=int(input("your credit score:"))
existing_debt=int(input("your debt:"))
if income >= 50000 and credit_score >= 700 and existing_debt <= 20000:
        print("Eligible")
elif income >= 30000 and credit_score >= 600 and existing_debt <= 40000:
        print("Review")
else:
        print("Reject")