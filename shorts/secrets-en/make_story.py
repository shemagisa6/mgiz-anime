import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 'secrets': 'secrets',
 'mais elle refuse': 'but she',
 'a tremblé': 'shook',
 'un secret de plus': 'one more secret',
 'se taisait': 'stopped talking',
 "c'était moi": 'was me',
 'rien du tout': 'nothing at all',
 'pas de chiffre': 'no number',
 "n'existent pas": "don't exist",
}
TEXTS = {'ILS SAVENT': 'THEY KNOW', 'RIEN': 'NOTHING', 'PARTIE 2 ?': 'PART 2?'}
lib_en.auto('secrets', PHR, TEXTS, 'Here, your secrets show on your head 🔢 (Part 1)',
            ['number', 'secrets', 'secret', 'three', 'one', 'zero', 'Mom', 'Lily', 'promised', 'me', 'nothing', 'exist', 'Subscribe'])
