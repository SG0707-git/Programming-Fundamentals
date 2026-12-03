while True:
  pets = []
  while True:
    user_pet = input("Enter type of pet (dog, cat, etc...): ")
    if user_pet == "done":
      break
    if user_pet == "":
      print("Please enter pet type: ")
      continue
    pet_age = input("Enter pet's age: ")
    try:
      age = int(pet_age)
    except ValueError:
      print("Please enter valid age (no decimals): ")
      continue
    else:
      break
  pets.append((user_pet, age))
    
  print("Here are your list", pets)
  add = input("Do you need to add more pets (yes/no)?: ")
  if add == "yes":
    continue
  else:
    print("Okay, bye!")
    break 
#the codes works properly and i tested it on the idle. Mariam
