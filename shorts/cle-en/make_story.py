import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 'Et quelque part': 'And somewhere',
 'une seule serrure': 'one single lock',
 'vingt ans': 'twenty years',
 'un four': 'an oven',
 'un vieux coffre': 'an old chest',
 "lettres d'amour": 'love letters',
 'pour elle': 'for her',
 'un chien': 'a dog',
 'essayé': 'tried',
 "n'ouvrent rien": "don't open",
 'la clé de Maman': "Mom's key",
 "n'ont jamais": 'never have',
 'la mairie': 'town hall',
 'porte rouge': 'red door',
 'dans la serrure': 'in the lock',
 'un long mur': 'a long wall',
 'des dizaines de clés': 'dozens of keys',
 "une voix d'enfant": "a kid's voice",
 'a soupiré': 'sighed',
}
TEXTS = {
 "N'OUVRE PAS": "DON'T OPEN",
 'MAIRIE': 'TOWN HALL',
 'MOI': 'ME',
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('cle', PHR, TEXTS, 'Here, everyone is born with a key 🔑 (Part 1)',
            ['key', 'keys', 'lock', 'oven', 'dog', 'Nothing', 'same', 'impossible', 'never', 'red', 'turned', 'identical', 'name', 'Mine', 'Another', 'Subscribe'])
