Python
ano_nasc = int(input("em que ano você nasceu?"))
idade = 2025 - ano-nasc
if idade < 16:
print("não pode votar")
elif 16 <= idade <28 or idade > 70:
print("Voto opcional.")

else:
print("Voto obrigatório.")
