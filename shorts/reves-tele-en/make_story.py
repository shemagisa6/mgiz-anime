import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 'à sept heures': "at seven o'clock",
 'dansait': 'dancing',
 'applaudi': 'clapped',
 'volait': 'stealing',
 'surveille': 'watching her',
 'jamais éteindre': 'never ever turn off',
 'reste noir': 'stays black',
 "s'est allumé": 'turned on',
 'dormait': 'was sleeping',
 'ne riait pas': 'not laughing',
 'bague rouge': 'red ring',
 'dans son dos': 'behind her back',
 'caché': 'hid',
 'deux enfants': 'two kids',
 'mon visage': 'my face',
}
TEXTS = {
 'NE DORS PAS': "DON'T SLEEP",
 '7 H 00': '7:00 AM',
 'INTERDIT': 'FORBIDDEN',
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('reves-tele', PHR, TEXTS, 'Here, your dreams are on TV 📺 (Part 1)',
            ['dreams', 'TV', 'black', 'turned', 'me', 'red', 'ring', 'memory', 'two', 'face', 'Subscribe', 'never'])
