import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 "il n'y a rien": "there's nothing",
 'mon nez': 'my nose',
 'mes bras': 'my arms',
 'un deux': 'a two',
 "l'autre": 'the other one',
 'je suis amoureuse': 'in love',
 'devenu un': 'a one',
 'un grand livre': 'a big book',
 'derrière moi': 'behind me',
 'inventé': 'made him up',
 'fait semblant': 'pretended',
 'tu étais là': 'there you were',
 'redevenu zéro': 'back to zero',
 "arrêté d'y croire": 'stopped believing',
 'vers moi': 'straight at me',
 'traversé': 'through me',
}
TEXTS = {
 "JE N'EXISTE PAS ?": "I DON'T EXIST?",
 'PARTIE 3 ?': 'PART 3?',
 'LÉA': 'LILY',
 'INÈS': 'EMMA',
 'ZOÉ': 'ZOE',
 'JADE': 'JADE',
 'THOMAS': 'THOMAS',
 'LUCAS': 'LUCAS',
 'ADAM': 'ADAM',
}
lib_en.auto('secrets-2', PHR, TEXTS, 'Here, your secrets show on your head 🔢 (Part 2)',
            ['secrets', 'nothing', 'exist', 'there', 'two', 'promised', 'love', 'one', 'sure', 'book', 'Except', 'Mom', 'made', 'believed', 'zero', 'yesterday', 'mayor', 'through', 'Subscribe'])
