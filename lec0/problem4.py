def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave {tip:.2f} $")


def dollars_to_float(d): #50.00
    dInt , dFloat = d.replace("$","").split(".")
    dInt , dFloat = float(dInt ) , float( dFloat)
    d = float(dInt + ( dFloat / 100 ))
    return d


def percent_to_float(p):
    p = int(p.replace("%",""))
    p = p/100
    return p


main()