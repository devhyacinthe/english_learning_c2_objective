"""Sessions supplémentaires du parcours (même format que dans a1.py)."""
from ._helpers import FORM, G, L, NOTE, R, TF

LISTENING = [
    [
        L("Two new keys", [("Grace", "Good morning, Liam. Here are your keys. The small key is for your desk. The big key is for the front door."), ("Liam", "Thank you. And what about the kitchen?"), ("Grace", "The kitchen is always open. There is tea and coffee, and it is free."), ("Liam", "Great. Where is my desk?"), ("Grace", "It is next to the window, near the printer.")],
          ("What is the small key for?", "The desk", "The kitchen", "The front door"), ("How much is the coffee?", "It is free", "One pound", "Two pounds"), ("Where is Liam's desk?", "By the window", "Behind the front door", "In the kitchen area"), NOTE("Liam's desk is near the ___.", "printer")),
        L("Priya's week", [("Priya", "I work in a shop from Tuesday to Saturday. I don't work on Sunday and Monday. On Monday I go swimming with my sister. On Sunday I stay at home and cook for my family. I like my job, but Saturday is difficult because the shop is very busy.")],
          ("Which day does Priya work?", "Tuesday", "Monday", "Sunday"), ("Who does she go swimming with?", "Her sister", "Her mother", "Her friend"), ("What does she do on Sunday?", "She cooks", "She swims", "She goes to a shop"), ("Why is Saturday difficult?", "There are many customers", "She starts very early in the morning", "She works alone in the shop")),
    ],
    [
        L("The broken printer", [("Jack", "Anna, can you help me? The printer doesn't work."), ("Anna", "Is there any paper in it?"), ("Jack", "Yes, there is a lot of paper, and the green light is on."), ("Anna", "Hmm. Use the printer on the second floor. I can call the technician."), ("Jack", "Can he come today?"), ("Anna", "No, he comes on Thursday.")],
          ("What is the problem?", "The printer doesn't work", "There is no paper in the machine", "The light in the office is off"), ("What colour is the light?", "Green", "Red", "Blue"), ("Which floor is the other printer on?", "The second", "The first", "The third"), ("When does the technician come?", "On Thursday", "On Tuesday", "Today")),
        L("Welcome to the museum", [("Tom", "Welcome to the City Museum. The museum opens at ten and closes at five. A ticket is eight pounds. For children it is three pounds. You can take photos, but please don't eat in the rooms. The café is on the ground floor, next to the shop.")],
          NOTE("The museum closes at ___.", "5", "five"), ("How much is a ticket for a child?", "£3", "£5", "£8"), ("What can visitors do in the rooms?", "Take photos", "Eat a sandwich", "Buy a ticket"), ("Where is the café?", "Next to the shop", "On the first floor", "Outside the museum")),
    ],
]

READING = [
    [
        R("Lucy's lunch break", "Lucy works in a bank. She has lunch at one o'clock every day. She doesn't eat in the bank because there isn't a kitchen. When it is sunny, she eats a sandwich in the park. When it rains, she goes to a small café with her friend Ben. On Fridays, all the team has lunch together in an Italian restaurant.",
          ("When does Lucy have lunch?", "At 1:00", "At 12:00", "At 2:00"), ("Why doesn't she eat in the bank?", "There is no kitchen", "It is too noisy for her", "She doesn't like her team"), ("Where does she eat on a sunny day?", "In the park", "In a café", "In the bank"), TF("Ben works in a café.", "Not given"), ("What happens on Fridays?", "The team eats together", "Lucy goes home for her lunch", "Lucy cooks Italian food")),
        G(("Our office ___ a big garden.", "has", "have", "having"), ("There ___ two chairs in the room.", "are", "is", "be"), ("The film starts ___ quarter past eight.", "at", "in", "on"), FORM("not / like", "She ___ coffee.", "doesn't like", "does not like"), ("Can you ___ French?", "speak", "speaks", "speaking")),
    ],
    [
        R("A message about Saturday", "Hi Marco,\nMy birthday party is on Saturday at my new flat. It starts at seven in the evening. My address is 14 Mill Street. The flat is on the third floor and there is no lift, sorry! Please bring some music. Don't bring food, because my mother is making a big dinner. You can park behind the building.\nSee you soon,\nElena",
          ("Why is Elena writing?", "To invite Marco", "To say sorry to Marco", "To thank Marco"), ("What time does the party start?", "7 p.m.", "3 p.m.", "2 p.m."), ("How do people get to the flat?", "They use the stairs", "They take the lift to floor three", "They go through a car park"), ("What does Marco need to bring?", "Music", "Dinner", "A present for her mother"), TF("Elena's flat is new.", "True")),
        G(("This is Paul. ___ is my boss.", "He", "His", "Him"), ("We ___ at work yesterday.", "were", "was", "are"), ("How ___ is this bag? It's £20.", "much", "many", "old"), ("Listen! The phone ___.", "is ringing", "ring", "rang"), ("I'm hungry. I would like ___ apple.", "an", "a", "some")),
    ],
]
