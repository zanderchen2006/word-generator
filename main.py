import random
import pyperclip


silben = [
    "ba","be","bi","bo","bu","da","de","di","do","du",
    "fa","fe","fi","fo","fu","ga","ge","gi","go","gu",
    "ha","he","hi","ho","hu","ja","je","ji","jo","ju",
    "ka","ke","ki","ko","ku","la","le","li","lo","lu",
    "ma","me","mi","mo","mu","na","ne","ni","no","nu",
    "pa","pe","pi","po","pu","ra","re","ri","ro","ru",
    "sa","se","si","so","su","ta","te","ti","to","tu",
    "va","ve","vi","vo","vu","wa","we","wi","wo","wu",
    "za","ze","zi","zo","zu",

    "cha","che","chi","cho","chu","sha","she","shi","sho","shu",
    "tha","the","thi","tho","thu","kha","khe","khi","kho","khu",
    "gra","gre","gri","gro","gru","bra","bre","bri","bro","bru",
    "dra","dre","dri","dro","dru","pra","pre","pri","pro","pru",

    "kla","kle","kli","klo","klu","gla","gle","gli","glo","glu",
    "pla","ple","pli","plo","plu","sma","sme","smi","smo","smu",
    "sna","sne","sni","sno","snu","spa","spe","spi","spo","spu",

    "nya","nye","nyi","nyo","nyu","rya","rye","ryi","ryo","ryu",
    "hya","hye","hyi","hyo","hyu","mya","mye","myi","myo","myu",

    "tsa","tse","tsi","tso","tsu","dza","dze","dzi","dzo","dzu",
    "kwa","kwe","kwi","kwo","kwu","gwa","gwe","gwi","gwo","gwu",

    "lae","lai","lao","lea","lei","leo","lia","lie","lio","liu",
    "nae","nai","nao","nea","nei","neo","nia","nie","nio","niu",

    "bae","bai","bao","bea","bei","beo","bia","bie","bio","biu",
    "dae","dai","dao","dea","dei","deo","dia","die","dio","diu",

    "rae","rai","rao","rea","rei","reo","ria","rie","rio","riu",
    "sae","sai","sao","sea","sei","seo","sia","sie","sio","siu"
]



satzzeichen = [".", ",", "!", "?"]

def main():
    wortanzahl = int(input("Wie viele Wörter? "))

    text = ""

    for _ in range(wortanzahl):
        silben_anzahl = random.randint(1, 5)
        wort = ""

        for _ in range(silben_anzahl):
            wort += random.choice(silben)


        if random.choice([True, False]):
            wort = wort.capitalize()


        if random.random() < 0.8:
            text += wort + " "
        else:
            text += wort + random.choice(satzzeichen) + " "

    print("\nText:")
    pyperclip.copy(text)
    print(pyperclip.paste())

main()