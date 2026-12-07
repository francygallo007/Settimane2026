
file = "Formula1_2024season_raceResults.csv"

def elabora_file(path_file):
    with open(path_file, encoding='utf-8') as f:
        righe = f.readlines()
        intestazione = righe[0].rstrip().split(",")
        risultati = []
        for riga in righe[1:]:
            record = dict()
            campi = riga.rstrip().split(",")
            for i in range(len(intestazione)):
                record[intestazione[i]] = campi[i]
            risultati.append(record)       
    return risultati

def pilota_veloce(risultati):
    più_giri_veloci = dict()
    for i in risultati:
        pilota = i["Driver"]
        if pilota in più_giri_veloci.keys():
            if i["Set Fastest Lap"] == "Yes":
                più_giri_veloci[pilota] += 1
        else:
            if i["Set Fastest Lap"] == "Yes":
                più_giri_veloci[pilota] = 1
            else:
                più_giri_veloci[pilota] = 0
    print(più_giri_veloci)

    return più_giri_veloci

def team_più_ritirato(risultati):
    più_ritirati = dict()
    for i in risultati:
        team = i["Team"]
        if team in più_ritirati.keys():
            if i["Time/Retired"] == "DNF":
                più_ritirati[team] += 1
        else:
            if i["Time/Retired"] == "DNF":
                più_ritirati[team] = 1
            else:
                più_ritirati[team] = 0
    print(più_ritirati)

    return più_ritirati

def massimo(dizionario):
    valore_max = 0
    for j in dizionario.items():
        if j[1] > valore_max:
            valore_max = j[1]
            chiave_max = j[0]
    return chiave_max, valore_max
        

risultati = elabora_file(file)
print(risultati)
più_giri_veloci = pilota_veloce(risultati)
pilota = massimo(più_giri_veloci)
print(f"Il maggior numero di giri veloci è {pilota[1]}, ottenuto da: {pilota[0]}")

ritiri = team_più_ritirato(risultati)
team = massimo(ritiri)
print(f"Il maggior numero di ririti è {team[1]}, ottenuto da: {team[0]}")èl