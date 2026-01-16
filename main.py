meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "CREEPY": "Algo aterrador, siniestro, o un suceso extraño",
            "ROLF": "Una respuesta a una broma",
            "SHEESH": "Una ligera desaprobacion",
            "AGGRO": "Ponerse agresivo o enojado"
            }

print("¡Bienvenido!")

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("La plabra no se enontro en el diccionario")
