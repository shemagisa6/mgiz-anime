import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 "d'appuyer dessus": 'to press it',
 'le droit': 'allowed',
 'croissants': 'croissants',
 'une plante': 'a plant',
 'un papier': 'a note',
 'a déjà appuyé': 'ever pressed',
 'sa maison était là': 'his house was still there',
 'juste à côté': 'right next',
 'poussière': 'dust',
 'propre': 'clean',
 'de la farine': 'some flour',
 'trace de doigt': 'a fingerprint',
 "j'appuie": 'I press it',
 'un carnet': 'a notebook',
 'la même phrase': 'the same sentence',
 'avant minuit': 'before midnight',
 'ils disparaissent': 'they all disappear',
 'minuit passé': 'past midnight',
 'un seul bruit': 'a single sound',
}
TEXTS = {
 '00:07': '12:07',
 'PARTIE 2 ?': 'PART 2?',
 'ILS DISPARAISSENT.': 'THEY DISAPPEAR.',
 'APPUIE': 'PRESS IT',
 'SINON,': "IF YOU DON'T,",
 "N'OUBLIE PAS": "DON'T FORGET",
 'INTERDIT': 'FORBIDDEN',
 "N'APPUIE PAS": "DON'T PRESS",
 'MÊME PAS UN PEU.': 'NOT EVEN A LITTLE.',
 'AVANT MINUIT.': 'BEFORE MIDNIGHT.',
 'CHAQUE NUIT': 'EVERY NIGHT',
 'NON.': 'NO.',
}
lib_en.auto('bouton', PHR, TEXTS, 'Here, every house has a red button 🔴 (Part 1)',
            ['red', 'button', 'nobody', 'No', 'dust', 'clean', 'Somebody', 'flour', 'fingerprint', 'white', 'me', 'forget', 'midnight', 'disappear', 'sound', 'Subscribe'])
