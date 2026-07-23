meme_dict = {
    "CRINGE": "Algo vergonhoso ou constrangedor.",
    "STALKEAR": "Investigar a vida de alguém online.",
    "GG": "Good Game, usado quando algo terminou bem.",
    "NPC": "Pessoa que parece agir sem pensar por conta própria.",
    "AURA": "Ter uma presença marcante.",
    "HATER": "pessoa que está constantemente criticando os outros.",
}

for i in range(6):
    word = input("Digite uma palavra: ")

    if word in meme_dict:
        print("Significado:", meme_dict[word])
    else:
        print("Essa palavra não está no dicionário.")
