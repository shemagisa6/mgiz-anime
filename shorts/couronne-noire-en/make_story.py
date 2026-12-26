import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
}
TEXTS = {
 '10 ANS': '10 YEARS',
 'MAIRIE': 'TOWN HALL',
 '100 ANS': '100 YEARS',
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('couronne-noire', PHR, TEXTS, 'Here, someone wakes up king every morning 👑 (Part 1)',
            ['crown', 'king', 'baker', 'Rose', 'Lily', 'gold', 'black', 'Grandpa', 'castle', 'Always', 'Subscribe', 'two'])
