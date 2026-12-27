import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 'pas de chauffeur': 'no driver',
 'un nom': 'a name',
 'tu montes': 'you get on',
 'plus beau souvenir': 'best memory',
 'fournée': 'batch',
 'avec son mari': 'with her husband',
 'une dent en or': 'gold tooth',
 "d'en parler": 'to talk',
 "si ce n'est pas": "if it's not",
 'jamais': 'never',
 'des années': 'for years',
 'est arrivé': 'came',
 'Maman': 'Mom',
 'son sac': 'her bag',
 'jamais montée': 'never been',
 'ouvertes': 'opened',
 'descendu': 'got off',
 'une vieille photo': 'an old photo',
 'toute petite': 'a little girl',
 'il y avait moi': 'there was me',
 "s'est arrêté": 'stopped',
 'aucun nom': 'no name',
 'ont claqué': 'slammed',
 'ont tourné la tête': 'turned to look',
 'est revenu': 'came back',
}
TEXTS = {
 'NE MONTE PAS': "DON'T GET ON",
 'PAPI': 'GRANDPA',
 'MAMAN': 'MOM',
 'PAS TON NOM ?': 'NOT YOUR NAME?',
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('bus', PHR, TEXTS, 'Here, a bus comes for you at night 🚌 (Part 1)',
            ['bus', 'night', 'name', 'driver', 'memory', 'Mom', 'never', 'promise', 'nobody', 'photo', 'me', 'slammed', 'passenger', 'Subscribe'])
