import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 "s'efface": 'gets erased',
 'la ville se cache': 'the whole town hides',
 'manteau gris': 'gray coats',
 "qui j'étais": 'who I was',
 'sous ma porte': 'under my door',
 'signaler': 'report',
}
TEXTS = {
 'IL VA PLEUVOIR': 'RAIN IS COMING',
 'TU AS UN CHAT': 'YOU HAVE A CAT',
 "IL S'APPELLE BISCUIT": 'HIS NAME IS BISCUIT',
 'CLÉS = TIROIR': 'KEYS = DRAWER',
 'ÉTEINS LE FOUR': 'TURN OFF THE OVEN',
 'On sait que tu': 'We know that you',
 "n'oublies pas.": "don't forget.",
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('pluie', PHR, TEXTS, 'Here, everyone forgets when it rains ☔ (Part 1)',
            ['rains', 'forgets', 'Everything', 'secret', 'never', 'sick', 'Except', 'gray', 'Lily', 'new', 'Three', 'wet', 'Subscribe'])
