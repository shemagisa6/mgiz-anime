import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib_en
# French words -> English words by sentence (lib_en.auto); PHR only where the word order differs
PHR = {
 'Où est Papa': 'Where is Dad',
 'Papa est en voyage': 'Dad is on a trip',
 'le chapeau': 'the hat',
 'marguerite': 'daisy',
 'bizarre': 'weird',
 'toujours dans la maison': 'still in the house',
}
TEXTS = {
 'NE MENS PAS': "DON'T LIE",
 'Ne lui dis rien.': "Don't tell him",
 'Il ne doit pas savoir': 'anything.',
 'que je suis toujours': 'I am still',
 'dans la maison.': 'in the house.',
 'PARTIE 2 ?': 'PART 2?',
}
lib_en.auto('fleurs', PHR, TEXTS, 'Here, lying grows a flower on your head 🌸 (Part 1)',
            ['lie', 'flower', 'honest', 'hat.', 'trip.', 'Dad', 'flowers.', 'black.', 'house.', 'Subscribe', 'never'])
