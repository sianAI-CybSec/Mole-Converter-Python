#CARANTO, CRISIANE JOSEF A.
#CHEMISTRY
#MOLE CONVERTER PROGRAM

import sys

#defining conversion calculations
def moleToGram(a):
    molarMass = float(input("Enter molar mass: "))
    gramRes = a * molarMass
    result = f"{gramRes:,.2f} grams"
    return result

def moleToAvo(a):
    avoRes = a * (6.022 * 10**23)
    result = f"{avoRes:,.2e} molecules"
    return result

def moleToLiters(a):
    litRes = a * 22.4
    result = f"{litRes:,.2f} liters"
    return result

def gramToMole(a):
    molarMass = float(input("Enter molar mass: "))
    moleG = a/molarMass
    result = f"{moleG:,.2f} moles"
    return result

def avoToMole(a):
    moleAvo = a/(6.022 * 10**23)
    result = f"{moleAvo:,.2f} moles"
    return result

def literToMole(a):
    moleLit = a/22.4
    result = f"{moleLit:,.2f} moles"
    return result

#=================================================================
#introductory interface
print("\n=====MOLE CONVERSION CALCULATOR=====\n")

print("SELECT CONVERSION: ")
print("1 - MOLES TO GRAMS")
print("2 - MOLES TO MOLECULES")
print("3 - MOLES TO LITERS")
print("4 - GRAMS TO MOLES")
print("5 - MOLECULES TO MOLES")
print("6 - LITERS TO MOLES\n")

try:
    #inputs number of calculations to be done
    calcNum = int(input("Enter number of operations to be done: "))
    if calcNum == 0:
        raise ValueError("No calculations done")
    elif calcNum < 0:
        raise ValueError("Repititions must be positive")

except ValueError as e:
    print(f"Input Error: {e}")
    sys.exit()

ctr = 0 #tracks number of calculations done

while ctr != calcNum:
    ctr += 1
    print("------------------------------------------")
    try:
        calc = int(input("Enter conversion to perform: "))
        #inputs number based on conversion calculation to perform
        strcalc = str(calc)
        if calc <= 0 or calc > 6:
            ctr -= 1
            raise ValueError("Enter valid calculation")
        val = float(input("Enter measurement to convert: "))
        #inputs the value to be converted
        if val < 0:
            ctr -= 1
            raise ValueError("Enter valid measurement")
        
    except ValueError as err:
        print(f"Input Error: {err}")
        
    else:
        #conditionals
        #based on 'calc' input, perform defined calculation
        if calc == 1:
            calcRes = moleToGram(val)
            initVal = f"{val:,.2f} moles"
            conversion = "MOLES TO GRAMS"
        elif calc == 2:
            calcRes = moleToAvo(val) 
            initVal = f"{val:,.2f} moles"
            conversion = "MOLES TO MOLECULES"
        elif calc == 3:
            calcRes = moleToLiters(val)
            initVal = f"{val:,.2f} moles"
            conversion = "MOLES TO LITERS"
        elif calc == 4:
            calcRes = gramToMole(val)
            initVal = f"{val:,.2f} grams"
            conversion = "GRAMS TO MOLES"
        elif calc == 5:
            calcRes = avoToMole(val)
            initVal = f"{val:,.2e} molecules"
            conversion = "MOLECULES TO MOLES"
        elif calc == 6:
            calcRes = literToMole(val)
            initVal = f"{val:,.2f} liters"
            conversion = "LITERS TO MOLES"

        #outputs
        print("\n==RESULTS==")
        print(f"CONVERSION {ctr}: {conversion}\n")
        print(f"Initial Value: {initVal}")
        print(f"Result: {calcRes}\n")
        print(f"{initVal} = {calcRes}\n")
        

else:
    #prints once number of calculations inputted are complete
    #when ctr == calcNum
    print("-=Calculations Completed=-")
    print("-=THANK YOU=-")


    





    
    
