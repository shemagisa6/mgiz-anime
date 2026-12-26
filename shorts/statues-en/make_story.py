import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 'les statues bougent': 'the statues move',
 'elles avancent': 'they keep walking',
 'on ne regarde jamais': 'you never look',
 "c'est tout": "that's all",
 'fermé tous les volets': 'closed all the shutters',
 'trou de la serrure': 'keyhole',
}
TEXTS = {
 'NE REGARDE PAS': "DON'T LOOK",
 'NE LA REGARDE JAMAIS': 'NEVER LOOK AT IT',
 '3 TOURS': '3 LAPS',
 '112': '100+',
 'MON NOM': 'MY NAME',
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('statues', PHR, TEXTS, 'Here, statues move when it snows ❄️ (Part 1)',
            ['snows', 'statues', 'move', 'never', 'Three', 'house', 'gone', 'boy', 'knocked', 'forbidden', 'name', 'Mine', 'Subscribe'])
