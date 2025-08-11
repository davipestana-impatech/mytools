import MYTOOLS as ferramentas

entrada = 101
while entrada <0 or entrada >100:
    entrada = int(input("Digite quantas casas decimais deseja: "))

print(f"3,{ferramentas.pi_real(entrada)}")
print(f"2,{ferramentas.e_real(entrada)}")

