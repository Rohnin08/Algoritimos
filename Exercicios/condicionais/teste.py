print("Casar ou comprar a Bike")
acima_do_peso = input("Você está acima do peso (s/n)? ")
objetivo = input("Você quer (p)erder ou (g)anhar peso (p/g)? ")
if acima_do_peso == 's' and objetivo == 'p':
   print("Melhor optar pela Bike!")
elif acima_do_peso == 's' and objetivo == 'g':
   print("Ok, corra para a igreja...")
elif acima_do_peso == 'n' and objetivo == 'g':
   print("Ok, corra para a igreja...")
elif acima_do_peso == 'n' and objetivo == 'p':
   print("Melhor optar pela Bike!")