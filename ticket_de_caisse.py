article = input("Article :")

prix = float(input("Prix : "))

quantité = int(input("Quantité :"))

remise_ = float(input("Remise en % :"))

total = prix * quantité  # 12.5 * 3 = 37.5
remise = total * remise_ / 100  # 37.5 * 10 / 100 = 3.75

a_payer = total - remise

# print(quantité, "x", article)
print("Total   :", format(total, ".2f"), "DH")
print("Remise  :", format(remise, ".2f"), "DH")
print("À payer :", format(a_payer, ".2f"), "DH")
