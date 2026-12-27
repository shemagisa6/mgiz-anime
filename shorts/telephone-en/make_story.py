import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 'ton numéro': 'own number',
 'toi qui réponds': 'the one who picks up',
 "s'appelle": 'calls',
 'le sel': 'the salt',
 'la fin': 'ends',
 'se dispute': 'a fight',
 'les réponses': 'the answers',
 'mon téléphone sonne': 'my phone rings',
 'demain': 'tomorrow',
 "il n'a pas sonné": "it didn't ring",
 'je ne peux pas': "I can't",
 "n'avait pas sonné": "hadn't rung",
 'ne répondait plus': 'stopped answering',
 'a sonné': 'rang',
 'une respiration': 'breathing',
 'frapper': 'knock',
 'ça a coupé': 'went dead',
 'trois petits coups': 'three little knocks',
}
TEXTS = {
 '20:00': '8:00',
 '20:10': '8:10',
 '21:00': '9:00',
 '00:00': '12:00',
 'PARTIE 2 ?': 'PART 2?',
 'NE RÉPONDS PAS': "DON'T ANSWER",
 "AUJOURD'HUI": 'TODAY',
 'DEMAIN': 'TOMORROW',
 "N'OUVRE PAS": "DON'T OPEN",
 'HIER': 'YESTERDAY',
}
lib_en.auto('telephone', PHR, TEXTS, 'Here, phones call yesterday 📞 (Part 1)',
            ['phones', 'phone', 'yesterday', 'tomorrow', 'salt', 'ring', 'Nothing', 'nothing', "can't", 'midnight', 'Mom', 'open', 'knocks', 'dead', 'Subscribe'])
