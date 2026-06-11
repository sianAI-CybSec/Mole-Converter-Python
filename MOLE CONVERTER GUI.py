import tkinter as tk
from tkinter import ttk, messagebox

# === Conversion Functions ===
def moleToGram(a, molarMass):
    gramRes = a * molarMass
    return f"{gramRes:,.2f} grams"

def moleToAvo(a):
    avoRes = a * (6.022 * 10**23)
    return f"{avoRes:,.2e} molecules"

def moleToLiters(a):
    litRes = a * 22.4
    return f"{litRes:,.2f} liters"

def gramToMole(a, molarMass):
    moleG = a / molarMass
    return f"{moleG:,.2f} moles"

def avoToMole(a):
    moleAvo = a / (6.022 * 10**23)
    return f"{moleAvo:,.2f} moles"

def literToMole(a):
    moleLit = a / 22.4
    return f"{moleLit:,.2f} moles"

# === GUI Functions ===
def perform_conversion():
    try:
        val = float(entry_value.get())
        conversion = conversion_choice.get()

        # Handle molar mass only when needed
        if conversion in ("Moles to Grams", "Grams to Moles"):
            try:
                molar_mass = float(entry_molar_mass.get())
            except ValueError:
                messagebox.showerror("Input Error", "Please enter a valid molar mass.")
                return
        else:
            molar_mass = None

        if val < 0:
            raise ValueError("Measurement must be positive")

        # Perform calculation
        if conversion == "Moles to Grams":
            result = moleToGram(val, molar_mass)
            initVal = f"{val:,.2f} moles"
        elif conversion == "Moles to Molecules":
            result = moleToAvo(val)
            initVal = f"{val:,.2f} moles"
        elif conversion == "Moles to Liters":
            result = moleToLiters(val)
            initVal = f"{val:,.2f} moles"
        elif conversion == "Grams to Moles":
            result = gramToMole(val, molar_mass)
            initVal = f"{val:,.2f} grams"
        elif conversion == "Molecules to Moles":
            result = avoToMole(val)
            initVal = f"{val:,.2e} molecules"
        elif conversion == "Liters to Moles":
            result = literToMole(val)
            initVal = f"{val:,.2f} liters"
        else:
            result = "Invalid conversion"
            initVal = ""

        label_result.config(
            text=f"Conversion: {conversion}\nInitial Value: {initVal}\nResult: {result}"
        )

    except ValueError as e:
        messagebox.showerror("Input Error", str(e))

def toggle_molar_mass_field(event=None):
    """Show molar mass entry only when needed"""
    if conversion_choice.get() in ("Moles to Grams", "Grams to Moles"):
        label_molar_mass.grid(row=2, column=0, padx=5, pady=5, sticky="w")
        entry_molar_mass.grid(row=2, column=1, padx=5, pady=5)
    else:
        label_molar_mass.grid_remove()
        entry_molar_mass.grid_remove()

# === Main Window ===
root = tk.Tk()
root.title("Mole Conversion Calculator")
root.geometry("500x350")

# Conversion type dropdown
label_conversion = tk.Label(root, text="Select Conversion:")
label_conversion.grid(row=0, column=0, padx=10, pady=10, sticky="w")

conversion_choice = ttk.Combobox(
    root,
    values=[
        "Moles to Grams",
        "Moles to Molecules",
        "Moles to Liters",
        "Grams to Moles",
        "Molecules to Moles",
        "Liters to Moles",
    ],
    state="readonly",
)
conversion_choice.grid(row=0, column=1, padx=10, pady=10)
conversion_choice.current(0)
conversion_choice.bind("<<ComboboxSelected>>", toggle_molar_mass_field)

# Value entry
label_value = tk.Label(root, text="Enter Value:")
label_value.grid(row=1, column=0, padx=5, pady=5, sticky="w")
entry_value = tk.Entry(root)
entry_value.grid(row=1, column=1, padx=5, pady=5)

# Molar mass entry (hidden by default)
label_molar_mass = tk.Label(root, text="Enter Molar Mass:")
entry_molar_mass = tk.Entry(root)

toggle_molar_mass_field()  # run once at start

# Convert button
btn_convert = tk.Button(root, text="Convert", command=perform_conversion)
btn_convert.grid(row=3, column=0, columnspan=2, pady=10)

# Result label
label_result = tk.Label(root, text="", font=("Arial", 12), justify="left")
label_result.grid(row=4, column=0, columnspan=2, padx=5, pady=10)

root.mainloop()
