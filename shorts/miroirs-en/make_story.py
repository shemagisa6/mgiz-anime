import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 "s'il va brûler": 'if he will burn',
 'brûler': 'burn',
 'dix bougies': 'ten candles',
 'nulle part': 'nowhere',
 'avec une serviette': 'with a towel',
 'Disparu': 'Missing',
 'drap noir': 'black sheet',
}
TEXTS = {
 'PAS DE DEMAIN': 'NO TOMORROW',
 'DEMAIN': 'TOMORROW',
 'NE JAMAIS COUVRIR': 'NEVER COVER IT',
 'NULLE PART': 'NOWHERE',
 'DISPARU': 'MISSING',
 '10 ANS, SWEAT TURQUOISE': '10 YEARS OLD, BLUE HOODIE',
 "SI VOUS L'AVEZ VU…": 'IF YOU SEE HIM…',
 '24 H': '24 HOURS',
 'DANS 100 ANS': 'IN 100 YEARS',
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('miroirs', PHR, TEXTS, 'Here, mirrors show tomorrow 🪞 (Part 1)',
            ['tomorrow', 'disappear', 'nobody', 'nowhere', 'crying', 'Never', 'Missing', 'mayor', 'smiled', 'mirrors', 'black', 'Subscribe'])
