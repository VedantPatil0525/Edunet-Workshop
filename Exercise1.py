appliances = {
    "Fan": True,
    "Light": True,
    "TV": False,
    "Air Conditioner": True,
    "Heater": False
}

print("Checking appliances for energy saving.!")

for appliance, status in appliances.items():
  if status:
    print(f"{appliance} is ON. Turning it OFF to save energy.")
    appliances[appliance] = False
  else:
    print(f"{appliance} is already OFF. No action needed.")

print("\nFinal status of appliances:")
for appliance, status in appliances.items():
  print(f"{appliance}: {'ON' if status else 'OFF'}")