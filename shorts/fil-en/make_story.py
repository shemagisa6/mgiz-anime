import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
}
TEXTS = {
 'NON': 'NO',
 'OUI': 'YES',
 '1 = OUI': '1 = YES',
 '2 = NON': '2 = NO',
 'JAMAIS': 'NEVER',
 'NE TIRE PAS': "DON'T PULL",
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('fil', PHR, TEXTS, 'Here, a red thread ties you to someone 🧵 (Part 1)',
            ['red', 'thread', 'dog', 'never', 'feel', 'well', 'moved', 'pulled', 'answered', 'Yes', 'Twice', 'hiding', 'second', 'Subscribe'])
