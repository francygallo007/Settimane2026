''' Dizionairo come mappa associativa
{ 
    (x,y) : 9
    (x,y) : 8
}

 Dizionario come record dati
 {"nome" : "Harry", "cognome" : "Potter", ...}
 {"nome" : "Hermione", "cognome" : "Granger", ...}
 '''

def leggi_dati(path_file_csv):
    with open(path_file_csv, "r", encoding='utf-8') as f:
        righe = f.readlines()
        intestazione = righe[0]
        intestazione = intestazione.rstrip()
        campi_intestazione = intestazione.split(",")
        risultati = []
        for riga in righe[1:]:
            record = dict()
            riga = riga.rstrip()
            campi = riga.split(",")
            for i in range(len(campi_intestazione)):
                record[campi_intestazione[i]] = campi[i]
            risultati.append(record)
    return risultati

def elabora_casate(dati):
    dati_casate = dict()
    for record in dati:
        casata = record["casata"]
        if casata in dati_casate.keys():
            dati_casate[casata].append(record["punti"])
        else: 
            dati_casate[casata] = [record["punti"]] 

    return dati_casate

def calcolo_media(dati):
    medie = dict()
    for entita in dati.keys():
        valori_singoli = dati[entita]
        somma = 0
        numero_valori = len(valori_singoli)
        for valore in valori_singoli:
            somma += float(valore)
        media = somma / numero_valori
        
        medie[entita] = media
    return medie
def stampa_in_ordine(mappa):
    chiavi_ordinate = sorted(mappa)
    print(chiavi_ordinate)
    for chiave in chiavi_ordinate:
        print(chiave, mappa[chiave])

dati = leggi_dati("risultati.csv")
print(dati)
dati_casate = elabora_casate(dati)
print(dati_casate)

medie_casate = calcolo_media(dati_casate)
print(medie_casate)

stampa_in_ordine(medie_casate)