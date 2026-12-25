from ._helpers import EXAM, G, L, R, W, chart

EXAMS = [
    EXAM(
        [
            L("A taxi to the airport", [("Tom", "Good morning. City Taxis."), ("Priya", "Hello. I need a taxi to the airport, please."), ("Tom", "For what time?"), ("Priya", "Half past five tomorrow morning. My plane is at eight."), ("Tom", "OK. What is your address?"), ("Priya", "Sixteen Garden Street. It's the house with the green door."), ("Tom", "Thank you. It's thirty-five pounds.")],
              ("What time does the woman want the taxi?", "5:30", "8:00", "6:30"), ("Where does she want to go?", "To the airport", "To the station", "To the office"), ("What colour is her door?", "Green", "Red", "White"), ("The taxi costs £___.", ["35", "thirty-five"])),
            L("My colleague Sam", [("Anna", "This is my colleague Sam. He is twenty-eight and he comes from Ireland. He is tall and he has a black beard. Sam is an engineer. He works from home on Mondays, and he comes to the office on the other days. At lunch he always eats soup, and in the evening he plays the guitar in a band.")],
              ("Where is Sam from?", "Ireland", "England", "Iceland"), ("When does Sam work at home?", "On Mondays", "On Fridays", "Every day"), ("What does he eat at lunch?", "Soup", "Salad", "Fish"), ("In the evening he plays the ___.", ["guitar"])),
        ],
        [
            R("Notice: the lift", "TO ALL STAFF\n\nThe lift is broken today. A man is coming at 3 pm to repair it. Please use the stairs.\n\nIs your office on the fifth floor? You can work in the library on the ground floor today. There are ten desks and good wifi.\n\nFor heavy boxes, please call Bill in reception. He can help you before 12 o'clock.\n\nThank you!", ("What is the problem?", "The lift doesn't work", "The stairs are closed", "The wifi is slow"), ("When does the repair man come?", "In the afternoon", "In the morning", "Tomorrow"), ("Where is the library?", "On the ground floor", "On the fifth floor", "Next to the lift"), ("What can Bill do?", "Carry boxes", "Repair the lift", "Open the library"), ("There are ___ desks in the library.", ["10", "ten"])),
            G(("My parents ___ in a small town.", "live", "lives", "living"), ("Is there ___ milk in the fridge?", "any", "a", "many"), ("Can you help ___, please?", "me", "I", "my"), ("The meeting is ___ Tuesday.", "on", "in", "at"), ("___ is that woman? She's my teacher.", "Who", "What", "Where")),
        ],
        [
            W("E-mail", 25, "You want to have lunch with a colleague, Tina. Write her an email.\n- Say when.\n- Say where you want to eat.\n- Ask a question.", "Hi Tina,\n\nDo you want to have lunch with me on Wednesday? There is a nice Italian café near the office. We can meet at 12:30. Do you like pizza?\n\nSee you,\nMark"),
            W("Lettre courte", 40, "You are staying with an English family next month. Write a short letter to them.\n- Say who you are.\n- Say when you arrive.\n- Say what you like to eat.\n- Say what you want to do.", "Dear Mr and Mrs White,\n\nMy name is Lucas. I am twenty-five years old and I am from Brazil. I arrive on Sunday 6 July at four o'clock. I like chicken and rice, but I don't eat fish. I want to speak English every day and I want to visit the museum. Thank you for your help!\n\nBest wishes,\nLucas"),
        ],
        ["What is your first name?", "How many people are there in your family?", "What do you do in the evening?", "What is the weather like today?"],
        ["The taxi is in front of the hotel.", "I have two brothers and one sister.", "Lunch is from twelve to one."],
        "Talk about a person you like at work, at school or in your family. Say who the person is, what he or she does and why you like him or her.",
        chart("Favourite drinks in the office", "", [("Coffee", 15), ("Tea", 9), ("Water", 5), ("Juice", 2)], "Talk about the chart. What do many people drink? What do only a few people drink?"),
        ["What do you eat in the morning?", "Do you like shopping? What do you buy?", "What is your favourite day of the week?"],
    ),
    EXAM(
        [
            L("At the hotel reception", [("Grace", "Good evening. Welcome to the Park Hotel."), ("Liam", "Good evening. I have a room for two nights. My name is Liam Ford."), ("Grace", "Thank you, Mr Ford. You are in room two hundred and four. Here is your key."), ("Liam", "What time is breakfast?"), ("Grace", "From seven to ten, in the restaurant on the left."), ("Liam", "Can I park my car here?"), ("Grace", "Yes, behind the hotel. It's free.")],
              ("How many nights does the man stay?", "Two", "Four", "Seven"), ("What is his room number? ___", ["204", "two hundred and four"]), ("Where is breakfast?", "In the restaurant", "In his room", "In a café"), ("Where can he park?", "Behind the hotel", "In the street", "Next to the restaurant")),
            L("A busy Saturday", [("Jack", "On Saturday I get up late, at ten. Then I clean the house and I go to the market. I buy fruit, cheese and flowers for my mother. In the afternoon, my son has a football match. I watch him with my wife. In the evening we don't cook. We eat fish and chips in front of the television. It's my favourite day!")],
              ("What time does Jack get up on Saturday?", "At ten", "At two", "At eight"), ("Who are the flowers for?", "His mother", "His wife", "His son"), ("Who plays football?", "Jack's son", "Jack's wife", "Jack"), ("In the evening they eat ___ and chips.", ["fish"])),
        ],
        [
            R("Emma's new flat", "Hi Zoe,\n\nI have a new flat! It is on the second floor and it has two bedrooms, a kitchen and a big living room. There isn't a garden, but there is a park in front of the building.\n\nI don't have a table or chairs, so I eat on the floor! My brother has an old table for me. He is bringing it on Sunday.\n\nCome and see me next week. You can take bus 12 and get off at the church.\n\nEmma", ("How many bedrooms are there?", "Two", "One", "Three"), ("What is in front of the building?", "A park", "A church", "A garden"), ("Why does Emma eat on the floor?", "She has no table", "Her kitchen is small", "She likes it"), ("Who is coming on Sunday?", "Her brother", "Zoe", "Her mother"), ("Zoe can take bus number ___.", ["12", "twelve"])),
            G(("There ___ three people in the room.", "are", "is", "has"), ("He never ___ breakfast.", "eats", "eat", "eating"), ("This book is cheap, but ___ books are expensive.", "those", "that", "this"), ("I am ___ than my sister.", "older", "old", "more old"), ("We ___ at home yesterday evening.", "were", "was", "are")),
        ],
        [
            W("E-mail", 25, "You have an English lesson tomorrow, but you want to change the time. Write an email to your teacher, Mr Bell.\n- Say what the problem is.\n- Give another time.\n- Say thank you.", "Dear Mr Bell,\n\nI am sorry, but I can't come to the lesson tomorrow at 5 pm. I have a meeting. Can we have the lesson on Friday at 6 pm?\n\nThank you,\nNora"),
            W("Lettre courte", 40, "You want to sell your bike. Write a short message for the office noticeboard.\n- Describe the bike.\n- Say how much it is.\n- Say why you are selling it.\n- Say how people can contact you.", "BIKE FOR SALE\n\nHello! I am selling my bike. It is blue and it is two years old. It is a good bike for the city and it has new lights. The price is £80. I am selling it because I have a car now. You can see it at my house after six o'clock. Please call Igor on 555 717 or come to my desk. Thank you!"),
        ],
        ["Where do you live?", "What time do you go to bed?", "Do you have a car or a bike?", "What sport do you like?"],
        ["Breakfast is from seven to ten.", "My sister works in a big hospital.", "Is there a bank near here?"],
        "Talk about your favourite place in your town. Say where it is, what you do there and who you go with.",
        chart("How our team learns English", "", [("Films", 11), ("Classes", 7), ("Books", 4), ("Games", 3)], "Talk about the chart. How do many people learn English? And you?"),
        ["What do you do on Sunday?", "Do you like cooking?", "What is in your bag today?"],
    ),
]
