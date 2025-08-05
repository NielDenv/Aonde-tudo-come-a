print("Calculadora")

while True:
 numero1 = float(input("Digite o primeiro numero (ou 'sair' para encerar): "))
 operador = input("Digite o Operador (+, -, *, /): ")
 numero2 = float(input("Digite o segundo numero: "))

 if operador == "+": 
    resultado = numero1 + numero2
 elif operador == "-":
    resultado = numero1 - numero2
 elif operador == "*":
    resultado = numero1 * numero2
 elif operador == "/":
  if numero2 != 0:
    resultado = numero1 / numero2
  else:
    resultado = "Erro: divisão por zero"
 else:
   resultado= "operador invalido"

 print("Resultado:", resultado)

 # Perguntar se quer continuar ou sair
 continuar = input("Deseja continuar? (Digite 'sair' para encerar ou pressione Enter para continuar): ")
 if continuar.lower() == "sair":
   print("Encerar a Calculadora...")
   break