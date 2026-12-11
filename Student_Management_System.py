def ajouter(cne,x,y,f,note):
    etudiant[cne]={
    "nom": x,
    "prenom": y,
    "filiere": f,
    "notes":note,
    "moyenne":m
    }
def afficher():
    for cne in etudiant:
        print("CNE :", cne)
        print("Nom :", etudiant[cne]["nom"])
        print("Prenom :", etudiant[cne]["prenom"])
def ajouter_notes(cne):
    print("les notes de :",etudiant[cne]["nom"])
    j=0
    note=[]
    while j<3:
        n=int(input("donner la note"))
        if n>=0 and n<=20:
            note.append(n)
            j+=1
    etudiant[cne]["notes"] = note
def calculer_moyenne(cne):
        notes = etudiant[cne]["notes"]

        if len(notes) == 0:
            m = 0
        else:
            m = sum(notes) / len(notes)

        etudiant[cne]["moyenne"] = m
def afficher_resultats():
    for cne in etudiant:
        m = etudiant[cne]["moyenne"]

        if m >= 10:
            print(cne, "Validé")
        else:
            print(cne, "Non validé")
def supprimer(cne):
    if cne in etudiant:
        del etudiant[cne]
        print("Etudiant supprimé avec succès")
    else:
        print("Etudiant introuvable")
etudiant={}
note=[]
m=0
for i in range(2):
    while True:
        cne=int(input("Donner CNE"))
        if cne in etudiant:
            print("Deja existe")
        else:
            break
    x=input("Donner le nom : ")
    y=input("Donner le prenom : ")
    f=input("Donner la filiere : ")
    etudiant[cne]={
    "nom": x,
    "prenom": y,
    "filiere": f,
    "notes":note,
    "moyenne":m
    }
while True:
    print("=" * 30, "GESTION DES ETUDIANTS", "=" * 30)
    print("1. Ajouter un étudiant")
    print("2. Afficher tous les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Ajouter les notes d'un étudiant")
    print("5. Calculer la moyenne")
    print("6. Afficher les résultats")
    print("7. Supprimer un étudiant")
    print("8. Quitter")
    print("=" * 80)
    choix = input("Votre choix : ")
    if choix=="1":
        while True:
            cne=int(input("Donner CNE"))
            if cne in etudiant:
                print("Deja existe")
            else:
                break
        x=input("Donner le nom : ")
        y=input("Donner le prenom : ")
        f=input("Donner la filiere : ")
        note=[]
        ajouter(cne,x,y,f,note)
    elif choix=="2":
        afficher()
    elif choix=="3":
        cne=int(input("CNE :"))
        if cne in etudiant:
            print("Trouver")
        else:
            print("non")
    elif choix=="4":
        cne = int(input("CNE :"))
        if cne in etudiant:
            ajouter_notes(cne)
            calculer_moyenne(cne)
        else:
            print("Etudiant introuvable")
    elif choix=="5":
        cne = int(input("CNE :"))
        if cne in etudiant:
            print("la moyenne ast : ",etudiant[cne]["moyenne"])
        else:
            print("Etudiant introuvable")
       
    elif choix=="6":
        afficher_resultats()
    elif choix=="7":
        cne=int(input("Donner CNE"))
        supprimer(cne)
    elif choix=="8":
        break
