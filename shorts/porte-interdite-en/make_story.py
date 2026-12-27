import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
}
TEXTS = {
 'INTERDIT': 'FORBIDDEN',
 'PAS ENCORE': 'NOT YET',
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('porte-interdite', PHR, TEXTS, 'Here, every house has a forbidden door 🚪 (Part 1)',
            ['door', 'Ever', 'Not', 'yet', 'Nobody', 'problem', 'knock', 'name', 'golden', 'key', 'impossible', 'mine', 'itself', 'voice', 'Subscribe'])
