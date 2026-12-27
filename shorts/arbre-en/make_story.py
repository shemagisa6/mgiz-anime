import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 'il fleurit': 'it blooms',
 'il perd': 'it loses',
 'la brioche': 'fresh bread',
 'le plus grand': 'the tallest',
 'potins': 'gossip',
 'tous les lundis': 'every Monday',
 'lundis': 'Monday',
 'en fleurs': 'in bloom',
 'tombé': 'fell',
 'une seule fleur': 'a single flower',
 'la peinture': 'paint',
 'un faux': 'a fake',
 'la forêt': 'the forest',
 'mon nom': 'my name',
 'mis des chaînes': 'put chains',
 'chaude': 'warm',
 'un cœur': 'a heart',
 'à battre': 'beating',
}
TEXTS = {
 'PARTIE 2 ?': 'PART 2?',
 'MOI': 'ME',
 'LUNDI': 'MONDAY',
 "C'EST LE MIEN": "THAT'S MINE",
 'FAUX': 'FAKE',
}
lib_en.auto('arbre', PHR, TEXTS, "Here, a tree grows when you're born 🌳 (Part 1)",
            ['tree', 'blooms', 'leaves', 'always', 'Always', 'paint', 'fake', 'forest', 'black', 'name', 'chains', 'warm', 'heart', 'Subscribe'])
