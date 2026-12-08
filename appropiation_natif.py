import Json

with open ("exemples/fn.json","r") as f:
    data = json.load(f)
L = data["largeur"]










if sol:
    valide = (sol[0]==data["depart"] and sol[-1] == data ["arrive"])
    for k in range(len(sol)-1):
        i = sol[k]
        j = sol[k+1]

        if A[i][j] != 1:
            valide = false
        print("solution valide : ",valide)
else:
    print("pas de soucis")

def indice_valide(i,n)

def analyser(data):
    largeur, hauteur = data("largeur")