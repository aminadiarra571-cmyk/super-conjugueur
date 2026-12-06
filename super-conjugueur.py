# Super Conjugueur - 10 temps : présent, passé composé, imparfait, passé simple, futur proche,
# futur simple, plus-que-parfait, conditionnel présent, impératif présent,
# subjonctif présent (verbes du 1er et du 2e groupe)
# Les verbes sont lus dans le fichier verbes_1_2_groupes

pronoms = ["je", "tu", "il/elle", "nous", "vous", "ils/elles"]
pronoms_subjonctif = ["que je", "que tu", "qu'il/elle", "que nous", "que vous", "qu'ils/elles"]

# ----- Terminaisons des temps simples -----
terminaisons_present1 = ["e", "es", "e", "ons", "ez", "ent"]
terminaisons_present2 = ["is", "is", "it", "issons", "issez", "issent"]
terminaisons_imparfait = ["ais", "ais", "ait", "ions", "iez", "aient"]
terminaisons_passe_simple1 = ["ai", "as", "a", "âmes", "âtes", "èrent"]
terminaisons_passe_simple2 = ["is", "is", "it", "îmes", "îtes", "irent"]
terminaisons_futur = ["ai", "as", "a", "ons", "ez", "ont"]
terminaisons_subj_present = ["e", "es", "e", "ions", "iez", "ent"]
terminaisons_subj_imparfait1 = ["asse", "asses", "ât", "assions", "assiez", "assent"]
terminaisons_subj_imparfait2 = ["isse", "isses", "ît", "issions", "issiez", "issent"]

# ----- Auxiliaire avoir (formes complètes) -----
avoir_present = ["ai", "as", "a", "avons", "avez", "ont"]
avoir_imparfait = ["avais", "avais", "avait", "avions", "aviez", "avaient"]
avoir_passe_simple = ["eus", "eus", "eut", "eûmes", "eûtes", "eurent"]
avoir_futur = ["aurai", "auras", "aura", "aurons", "aurez", "auront"]
avoir_conditionnel = ["aurais", "aurais", "aurait", "aurions", "auriez", "auraient"]
avoir_subj_present = ["aie", "aies", "ait", "ayons", "ayez", "aient"]
avoir_subj_imparfait = ["eusse", "eusses", "eût", "eussions", "eussiez", "eussent"]
avoir_imperatif = ["aie", "ayons", "ayez"]

# ----- Auxiliaire être (formes complètes) -----
etre_present = ["suis", "es", "est", "sommes", "êtes", "sont"]
etre_imparfait = ["étais", "étais", "était", "étions", "étiez", "étaient"]
etre_passe_simple = ["fus", "fus", "fut", "fûmes", "fûtes", "furent"]
etre_futur = ["serai", "seras", "sera", "serons", "serez", "seront"]
etre_conditionnel = ["serais", "serais", "serait", "serions", "seriez", "seraient"]
etre_subj_present = ["sois", "sois", "soit", "soyons", "soyez", "soient"]
etre_subj_imparfait = ["fusse", "fusses", "fût", "fussions", "fussiez", "fussent"]
etre_imperatif = ["sois", "soyons", "soyez"]

# Futur proche : aller (présent) + infinitif
aller_present = ["vais", "vas", "va", "allons", "allez", "vont"]

# Un auxiliaire = une liste des 8 listes ci-dessus (dans cet ordre)
auxiliaire_avoir = [avoir_present, avoir_imparfait, avoir_passe_simple, avoir_futur,
                    avoir_conditionnel, avoir_subj_present, avoir_subj_imparfait,
                    avoir_imperatif]
auxiliaire_etre = [etre_present, etre_imparfait, etre_passe_simple, etre_futur,
                   etre_conditionnel, etre_subj_present, etre_subj_imparfait,
                   etre_imperatif]

# Quelques verbes qui se conjuguent avec être aux temps composés
verbes_etre = ["arriver", "entrer", "rentrer", "rester", "tomber", "retomber",
               "monter", "remonter", "passer", "repasser", "retourner", "décéder"]

# ----- Les 16 temps -----
noms_temps = ["Indicatif - Présent",
              "Indicatif - Imparfait",
              "Indicatif - Passé simple",
              "Indicatif - Futur simple",
              "Indicatif - Passé composé",
              "Indicatif - Plus-que-parfait",
              "Indicatif - Passé antérieur",
              "Indicatif - Futur antérieur",
              "Conditionnel - Présent",
              "Conditionnel - Passé",
              "Subjonctif - Présent",
              "Subjonctif - Passé",
              "Subjonctif - Imparfait",
              "Subjonctif - Plus-que-parfait",
              "Impératif - Présent",
              "Impératif - Passé",
              "Indicatif - Futur proche"]

# Les 9 temps du menu (dans l'ordre du cours), avec leur numéro dans noms_temps
ordre_menu = [1, 5, 2, 3, 17, 4, 6, 9, 15, 11]

# Pour chaque temps : position de la liste de l'auxiliaire à utiliser
# (-1 veut dire : temps simple, pas d'auxiliaire)
positions_auxiliaires = [-1, -1, -1, -1, 0, 1, 2, 3, -1, 4, -1, 5, -1, 6, -1, 7, -1]

# Deux listes en parallèle : le verbe numéro i a pour groupe liste_groupes[i]
liste_verbes = []
liste_groupes = []


def lire_fichier(nom_fichier):
    fichier = open(nom_fichier, "r", encoding="utf-8")
    numero_ligne = 0
    for ligne in fichier:
        numero_ligne = numero_ligne + 1
        # la ligne 1 contient seulement les titres "verbe;groupe"
        if numero_ligne > 1:
            ligne = ligne.strip()
            if ligne != "":
                morceaux = ligne.split(";")
                liste_verbes.append(morceaux[0].lower())
                liste_groupes.append(int(morceaux[1]))
    fichier.close()


def chercher_verbe(verbe):
    # renvoie la position du verbe dans la liste, ou -1 s'il n'existe pas
    for i in range(len(liste_verbes)):
        if liste_verbes[i] == verbe:
            return i
    return -1


def ajouter_pronom(i, forme):
    # i = numéro du pronom (0 pour "je", 1 pour "tu", ...)
    # élision : j'aime au lieu de je aime
    if i == 0 and forme[0] in "aeiouyhéèâêîôû":
        return "j'" + forme
    return pronoms[i] + " " + forme


def ajouter_pronom_subjonctif(i, forme):
    if i == 0 and forme[0] in "aeiouyhéèâêîôû":
        return "que j'" + forme
    return pronoms_subjonctif[i] + " " + forme


def adapter_radical(radical, terminaison):
    # devant a, o, â : g devient ge et c devient ç (mangeais, plaçons)
    if terminaison[0] in "aoâ":
        if radical[-1] == "g":
            return radical + "e"
        if radical[-1] == "c":
            return radical[:-1] + "ç"
    return radical


def formes_simples(verbe, groupe, temps):
    # renvoie les 6 formes (sans pronom) d'un temps simple
    radical = verbe[:-2]
    formes = []
    for i in range(6):
        if temps == "futur":
            forme = verbe + terminaisons_futur[i]
        elif temps == "conditionnel":
            forme = verbe + terminaisons_imparfait[i]
        else:
            base = radical
            if temps == "present":
                if groupe == 1:
                    fin = terminaisons_present1[i]
                else:
                    fin = terminaisons_present2[i]
            elif temps == "imparfait":
                fin = terminaisons_imparfait[i]
                if groupe == 2:
                    base = radical + "iss"
            elif temps == "passe_simple":
                if groupe == 1:
                    fin = terminaisons_passe_simple1[i]
                else:
                    fin = terminaisons_passe_simple2[i]
            elif temps == "subj_present":
                fin = terminaisons_subj_present[i]
                if groupe == 2:
                    base = radical + "iss"
            else:  # subj_imparfait
                if groupe == 1:
                    fin = terminaisons_subj_imparfait1[i]
                else:
                    fin = terminaisons_subj_imparfait2[i]
            if groupe == 1:
                base = adapter_radical(base, fin)
            forme = base + fin
        formes.append(forme)
    return formes


def participe_passe(verbe, groupe):
    radical = verbe[:-2]
    if groupe == 1:
        return radical + "é"
    return radical + "i"


def formes_composees(verbe, groupe, position_aux):
    # auxiliaire (avoir ou être) + participe passé
    if verbe in verbes_etre:
        auxiliaire = auxiliaire_etre
    else:
        auxiliaire = auxiliaire_avoir
    liste_aux = auxiliaire[position_aux]
    pp = participe_passe(verbe, groupe)
    formes = []
    for forme_aux in liste_aux:
        formes.append(forme_aux + " " + pp)
    return formes


def conjuguer(verbe, groupe, numero):
    # numero = numéro du temps dans noms_temps (de 1 à 17) ; renvoie les lignes à afficher
    position_aux = positions_auxiliaires[numero - 1]
    lignes = []

    # --- Impératif (pas de pronoms) ---
    if numero == 15:
        present = formes_simples(verbe, groupe, "present")
        if groupe == 1:
            forme_tu = present[2]   # chante (sans le s)
        else:
            forme_tu = present[1]   # finis
        return [forme_tu, present[3], present[4]]
    if numero == 16:
        return formes_composees(verbe, groupe, position_aux)

    # --- Les autres temps ---
    if position_aux != -1:
        formes = formes_composees(verbe, groupe, position_aux)
    elif numero == 17:
        formes = []
        for i in range(6):
            formes.append(aller_present[i] + " " + verbe)
    elif numero == 1:
        formes = formes_simples(verbe, groupe, "present")
    elif numero == 2:
        formes = formes_simples(verbe, groupe, "imparfait")
    elif numero == 3:
        formes = formes_simples(verbe, groupe, "passe_simple")
    elif numero == 4:
        formes = formes_simples(verbe, groupe, "futur")
    elif numero == 9:
        formes = formes_simples(verbe, groupe, "conditionnel")
    elif numero == 11:
        formes = formes_simples(verbe, groupe, "subj_present")
    else:
        formes = formes_simples(verbe, groupe, "subj_imparfait")

    subjonctif = numero == 11 or numero == 12 or numero == 13 or numero == 14
    for i in range(6):
        if subjonctif:
            lignes.append(ajouter_pronom_subjonctif(i, formes[i]))
        else:
            lignes.append(ajouter_pronom(i, formes[i]))
    return lignes


def afficher_temps(verbe, groupe, numero):
    print("")
    print("=== " + noms_temps[numero - 1] + " ===")
    lignes = conjuguer(verbe, groupe, numero)
    for ligne in lignes:
        print(ligne)


def menu():
    print(" -------------------------------------------------")
    print("|                                                 |")
    print("|       Bienvenue dans le super conjugueur        |")
    print("|                                                 |")
    print(" -------------------------------------------------")
    print("- taper 1 pour voir la liste des verbes")
    print("- taper 2 pour conjuguer un verbe à un temps")
    print("- taper 3 pour conjuguer un verbe à tous les temps")
    print("- taper 0 pour revenir au menu")
    print("- taper 10 pour quitter")
    choix = input("Entre ton choix : ")
    return choix.strip()


def demander_suite():
    choix = input("Taper 0 pour continuer et 10 pour quitter : ")
    return choix.strip()


def demander_temps():
    print("Choisis le temps :")
    for i in range(len(ordre_menu)):
        print(i + 1, "-", noms_temps[ordre_menu[i] - 1])
    texte = input("Numéro du temps : ")
    texte = texte.strip()
    if texte.isdigit():
        numero = int(texte)
        if numero >= 1 and numero <= len(ordre_menu):
            return ordre_menu[numero - 1]
    return 0


def application():
    choix = "0"
    while True:
        if choix == "0":
            choix = menu()

        elif choix == "1":
            print("Voilà la liste de tous les verbes :")
            for verbe in liste_verbes:
                print(verbe)
            choix = demander_suite()

        elif choix == "2":
            verbe = input("Entre un verbe : ")
            verbe = verbe.strip().lower()
            position = chercher_verbe(verbe)
            if position == -1:
                print("Verbe introuvable dans la base.")
            else:
                numero = demander_temps()
                if numero == 0:
                    print("Numéro de temps invalide.")
                else:
                    afficher_temps(verbe, liste_groupes[position], numero)
            choix = demander_suite()

        elif choix == "3":
            verbe = input("Entre un verbe : ")
            verbe = verbe.strip().lower()
            position = chercher_verbe(verbe)
            if position == -1:
                print("Verbe introuvable dans la base.")
            else:
                for numero in ordre_menu:
                    afficher_temps(verbe, liste_groupes[position], numero)
            choix = demander_suite()

        elif choix == "10":
            print("Merci d'avoir utilisé notre application, à bientôt !")
            break

        else:
            print("Choix invalide, retour au menu.")
            choix = "0"


# ----- Programme principal -----
lire_fichier("verbes_1_2_groupes")
print(len(liste_verbes), "verbes chargés")
application()


