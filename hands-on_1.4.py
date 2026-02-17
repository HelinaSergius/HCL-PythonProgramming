amount=int(input("Enter the amount:"))
if amount<1000:
    discount=0
elif amount>=1000 and amount<5000:
    discount=amount*0.05
else:
    discount=amount*0.10
final_amount=amount-discount
print(final_amount)