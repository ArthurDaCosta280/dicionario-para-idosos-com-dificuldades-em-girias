meme_dict = {
    "CRINGE": "Algo vergonhoso ou constrangedor",
    "STALKEAR": "Investigar a vida de alguém online",
    "ARROBA": "nome ou perfil de alguém em redes sociais",
    "VDD": "abreviação da palavra 'verdade'",
    "BISCOITAR": "postar algo apenas para chamar a atenção",
    "HATER": "pessoa que está constantemente criticando os outros",
    "VLW": "abreviação da palavra 'valeu'"
}

# Exemplo de como acessar um significado:
# print(meme_dict["HATER"])
word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
if word in meme_dict.keys():
    print (meme_dict[word])
else:
    print ('descuplpe nao temos essa palavra')
