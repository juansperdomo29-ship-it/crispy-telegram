meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "SIX-SEVEN": "niño gritando fuera de contexxto",
            "BTW":"dejalo asi",
            "MILI PILI":"chica fesa, chica puppy, chica gomela"
            "LA CHIRIS":"algo imposible"
            "GHOSTEAR":"desaparecer sin dar explicaión"
            }
for i in range(5):
    word = input("escribe una palabra que no entiendas (¡Con mayusculas!): ")
    lista_llaves = meme_dict.keys()
    if wword in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("esa palabra no existe")
