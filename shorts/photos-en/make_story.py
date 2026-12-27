import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 'à la même place': 'in the same place',
 'tout le gâteau': 'the whole cake',
 "un clin d'œil": 'winks',
 'tire la langue': 'sticks out',
 'jamais une photo': 'never turn',
 'ne souriait plus': "wasn't smiling",
 'revenir': 'come back',
 "m'a réveillé": 'woke me',
 'du mur': 'the wall',
 'de la photo': 'the photo',
 'je ne pouvais pas': "I couldn't",
 'la main posée': 'his hand',
 'il y avait une main': 'there was a hand',
 'Il a pris': 'He took',
}
TEXTS = {
 "C'EST QUI ?": 'WHO IS HE?',
 'LUNDI': 'MONDAY',
 'MARDI': 'TUESDAY',
 'MERCREDI': 'WEDNESDAY',
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('photos', PHR, TEXTS, 'Here, photos move at night 📸 (Part 1)',
            ['photos', 'photo', 'cake', 'winks', 'never', 'broken', 'Monday', 'Tuesday', 'Wednesday', 'door', 'open', 'back', 'knocks', 'man', 'hand', 'Subscribe'])
