print("Bom Dia! Vamos ajustar essa escala 😄!")
sv = int(
    input(
        "Quantos soldados que concorrem a guarda estão prontos na 1ª Cia?:  "))
poty = int(
    input(
        "Quantos soldados que concorrem a guarda estão prontos na 2ª Cia?:  "))
ccap = int(
    input("Quantos soldados que concorrem a guarda estão prontos na Ccap?:  "))
resposta = sv + poty + ccap
guarda = int(
    input("Quantos soldados você precisa para compor a guarda?:  "))
svp = float((sv / resposta) * guarda)
potyy = float((poty / resposta) * guarda)
ccapp = float((ccap / resposta) * guarda)

if round(svp)+round(potyy)+round(ccapp)==guarda:
   print("Efetivo distribuido com sucesso:")
   print("Da 1 Cia:",round(svp))
   print("Da 2 Cia:",round(potyy)) 
   print("Da Ccap:",round(ccapp))
elif int(svp)+round(potyy)+round(ccapp)==guarda:
   print("Efetivo distribuido com sucesso:")
   print("Da 1 Cia:",int(svp))
   print("Da 2 Cia:",round(potyy)) 
   print("Da Ccap:",round(ccapp))
elif round(svp)+int(potyy)+round(ccapp)==guarda:
   print("Efetivo distribuido com sucesso:")
   print("Da 1 Cia:",round(svp))
   print("Da 2 Cia:",int(potyy)) 
   print("Da Ccap:",round(ccapp))
elif round(svp)+round(potyy)+int(ccapp)==guarda:    
   print("Efetivo distribuido com sucesso:")
   print("Da 1 Cia:",round(svp))
   print("Da 2 Cia:",round(potyy)) 
   print("Da Ccap:",int(ccapp))


print("Precisando, só chamar 😄!")    