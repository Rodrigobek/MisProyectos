def prueba():
    l = []
    l.append("a")
    print(l)

def numApariciones(txt,palabras):
    txtLower = txt.lower()
    for contar in palabras:
        apariciones = txtLower.count(contar)
        print(f"La letra {contar} aparece {apariciones} a lo largo del texto")

def totalPalabras(txt):
    all = len(txt)
    espacios = len(txt.split(" "))
    print(f"El total de caracteres en el texto es de {all-espacios+1}")

def inicioFin(txt):
    print(f"El primer caracter del texto es {txt[0]}")
    print(f"El último carácter del texto es {txt[len(txt)-1]}")   

def main():
    print("Programa para realizar operaciones sobre texto")
    txt = input("Primero ingresa el texto que sea de tu intere:\n")
    print("Ahora ingresa tres letras para hacer operaciones con ellas")
    palabras = []
    for letras in range (1,4):
        letra = input(f"Ingresa la letra#{letras}: ")
        palabras.append(letra.lower())
    numApariciones(txt.lower(),palabras)
    totalPalabras(txt.lower())
    inicioFin(txt.lower())
    
main()
#prueba()
txt = "Hola hoy vamos a jugar" #22 en total (18 sin contar espacios)
#print(len(txt))