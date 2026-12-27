import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 'À minuit pile': 'At midnight sharp',
 'doit dormir': 'must be asleep',
 'éteint la lumière': 'turns off',
 'même debout': 'standing up',
 'trois réveils': 'three alarms',
 'à clé': 'lock',
 'se déverrouiller': 'unlock',
 'ont ouvert les yeux': 'opened their eyes',
 'Je suis sorti': 'I went outside',
}
TEXTS = {
 'NE TE RÉVEILLE PAS': "DON'T WAKE UP",
 '23:59': '11:59 PM',
 '00:00': '12:00',
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('minuit', PHR, TEXTS, 'Here, everyone must sleep at midnight 🌙 (Part 1)',
            ['midnight', 'Midnight', 'asleep', 'Everyone', 'Nobody', 'Nothing', 'unlock', 'Mom', 'alone', 'Lily', 'eyes', 'seen', 'Subscribe'])
