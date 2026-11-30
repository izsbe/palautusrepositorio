## Mitä huomioita Copilot teki koodistasi?
Copilot huomioi medium issuen siinä että olin muuttanut won_point() metodin toimintaa refaktoroinnin yhteydessä. Alkuperäinen koodi tarkisti, että pelaajan nimi on "player1". Olin kuitenkin muuttanut tarkistuksen käyttämään self.player1_name muututjaa. Tämä voisi muuttaa pisteiden kohdentumista oikealle pelaajalle, jos pelissä käytettäisiin muita pelaaja nimiä.

## Olivatko ehdotetut muutokset hyviä?
Mielestäni ehdotus oli hyvä, koska refaktoroinnin tarkoituksena oli parantaa koodin luettavuutta muuttamatta ohjelman toimintaa. Hyväksyin Copilotin ehdottaman muutoksen, koska se palautti alkuperäisen toiminnan.

## Kuinka hyödylliseksi koit Copilotin tekemän katselmoinnin?
Katselmointi oli hyödyllinen, koska copilot huomasi tekemäni virheellisen muutoksen toiminnalisuuteen, jota en itse eikä testitkään huomanneet.

## Huomasiko Copilot jotain, minkä olisit itse jättänyt huomaamatta? Entä jäikö siltä jotain oleellista huomaamatta?
Copilot huomasi mahdollisen virheen jota en itse huomannut. Katselmoinnissa ei tullut esille muita selkeitä ongelmia, mutta se ei tietenkään tarkoita että koodi olisi ollut välttämättä täydellistä. En kuitenkaan usko että copilotilta jäi mitään kovin oleellista huomaamatta, olin tyytyväinen jo ennen katselmointia palauttamaani refaktorointiin (vaikka on siis erittäin hyvä että väärä muutos jäi kuitenkin tässä kiinni).

## Miltä Copilotin kommentit tuntuivat verrattuna siihen, että saman palautteen olisi antanut tiimikaveri? Mitä palautteen antamisessa kannattaa ottaa huomioon, kun katselmoijana on ihminen?
Haluaisin uskoa, että pystyisin ottamaan samanlaisen palauteen myös yhtälailla ihmiseltä vastaan. On kuitenkin totta että ihmisten välisessä katselmoinnissa on ehkä enemmän pelissä, kuten esim. sosiaaliset suhteet, psykologinen turvallisuus, tunteet, ym. Välineeltä on ehkä helpompi ottaa palautetta vastaan, koska on helpompaa luottaa että palautteeseen ei vaikuta mitkään ulkoiset asiat. Copilot antaa palautetta tosi suoraan ilman että se kuulostaa mitenkään tylyltä toisin kuin jos saman palautteen saisi tosiaan tiimikaverilta. Toisaalta tiimikaveri osaisi ehkä kysyä hyviä kysymyksiä ja ottaa yhteisen projektin kokonaisuuden huomioon.