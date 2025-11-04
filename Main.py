meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Una palaba que se refiere tambien algo gracioso.",
            "ROFL": "una respuesta a una broma.",
            "SHEESH": "ligera desaprobación.",         
            "CREEPY": "aterrador, siniestro.",            
            "AGGRO": "ponerse agresivo-enojado.",
            }
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
if word in meme_dict.keys():
    print(word, ":", palabra[word])
else:
   print("No entendi la palabra")-----
