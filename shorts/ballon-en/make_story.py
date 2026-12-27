import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 'jamais jamais': 'never ever',
 'Gérard': 'Gerald',
 'troisième': 'third',
 'tout ridé': 'wrinkled',
 'Comme moi': 'Just like me',
 'plus jamais': 'never laugh',
 'au maire': 'the mayor',
 'rouge': 'red',
 'vers le ciel': 'to the sky',
 'vers la forêt': 'toward the forest',
 'pas de vent': 'no wind',
 'de plus en plus fort': 'harder and harder',
 "il s'est arrêté": 'it stopped',
 'à une pierre': 'to a rock',
 'dans les nuages': 'into the clouds',
 'un deuxième ballon': 'a second balloon',
 'comme le mien': 'like mine',
 'mon nom': 'my name',
 'un autre nom': 'another name',
 'tu es qui': 'who are you',
}
TEXTS = {
 'NE LÂCHE PAS': "DON'T LET GO",
 'JAMAIS': 'NEVER',
 'GÉRARD': 'GERALD',
 'N°3': '#3',
 'MOI': 'ME',
 'NOA': 'NOAH',
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('ballon', PHR, TEXTS, 'Here, never let go of your balloon 🎈 (Part 1)',
            ['balloon', 'never', 'ever', 'Gerald', 'third', 'red', 'forest', 'wind', 'string', 'clouds', 'second', 'name', 'another', 'who', 'Subscribe'])
