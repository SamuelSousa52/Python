print(".............Investimento/Cálculo (Juros Compostos).............")

principal = float(input("amount?: "))

rate = float(input("rate?: "))

years = int(input("years?: "))

interest = int(input("interest per year?: "))


rate_decimal = rate / 100


amount = principal * (1 + rate_decimal / interest) ** (interest * years)


print(f"${principal} invested at {rate}% for {years} years")
print(f"compounded {interest} times per year is ${amount}.")
