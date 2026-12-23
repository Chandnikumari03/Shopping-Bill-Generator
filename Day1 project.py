Customer_name=input("Enter the Customer name =")

Product1=input("Enter the fist Product name =")
Product2=input("Enter the second Product name =")
Product3=input("Enter the Third Product name =")

Quantity1=int(input("Enter the Quantity of product1 ="))
Quantity2=int(input("Enter the Quantity of product2 ="))
Quantity3=int(input("Enter the Quantity of product3 ="))

Product_price1=int(input("Enter the price1 ="))
Product_price2=int(input("Enter the price2 ="))
Product_price3=int(input("Enter the price3 ="))

total1 =Quantity1*Product_price1
total2=Quantity2*Product_price2
total3=Quantity3*Product_price3

Grand_total=total1+total2+total3

Discount=Grand_total*10/100 #Discount: 10% of the original bill.
Texable_Amount=Grand_total-Discount #axable Amount: Subtotal minus discount.
GST=Texable_Amount*18/100 #GST: 18% of the taxable amount.
Final_Amount=Texable_Amount+GST #Taxable amount plus GST


print("---------Shopping Bill-------")

print("Customer Name:" ,Customer_name)

print("Product Name1:" ,Product1)
print("Quantity 1:",Quantity1)
print("Product_Price1:",Product_price1)
print("Total_product1: ",total1)

print("Product Name2:" ,Product2)
print("Quanity 2:" ,Quantity2)
print("Product_Price2:",Product_price2)
print("Total_product2: ",total2)

print("Product Name3:" ,Product3)
print("Quanity 3:" ,Quantity3)
print("Product_price3:",Product_price3)
print("Total_product3: ",total3)

print("------------------------")
print("Grand_Total:",Grand_total)
print("Discount:" ,Discount)
print("Texable_Amount:" ,Texable_Amount)
print("GST:" ,GST)
print("Final_Amount:", Final_Amount)