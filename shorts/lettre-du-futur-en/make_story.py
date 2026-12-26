import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
}
TEXTS = {
 'PRENDS TON': 'TAKE YOUR',
 'PARAPLUIE': 'UMBRELLA',
 'MARDI.': 'TUESDAY.',
 'COURAGE.': 'COURAGE.',
 'CHER MOA,': 'DEER ME,',
 'SA VA ?': 'HOW R YOO ?',
 "C'EST TOA.": 'ITS YOO.',
 'NE FAIS CONFIANCE': "DON'T TRUST",
 'À PERSONNE.': 'ANYONE.',
 'MÊME PAS À MOI.': 'NOT EVEN ME.',
 'ILS SAVENT': 'THEY KNOW',
 'QUE TU SAIS.': 'THAT YOU KNOW.',
 'CACHE LA': 'HIDE THE',
 'PREMIÈRE LETTRE.': 'FIRST LETTER.',
 'REGARDE DEHORS.': 'LOOK OUTSIDE.',
 'MAINTENANT.': 'NOW.',
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('lettre-du-futur', PHR, TEXTS, 'Here, you get a letter from the future ✉️ (Part 1)',
            ['letter', 'future', 'umbrella', 'Courage', 'mailman', 'birthday', 'anyone', 'Mom', 'second', 'third', 'outside', 'Now', 'Subscribe'])
