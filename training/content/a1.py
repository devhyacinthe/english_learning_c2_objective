from ._helpers import G, L, R, W, chart

CONTENT = {
    "listening": [
        [
            L("At reception", [("Tom", "Hello. Can I help you?"), ("Anna", "Hello. My name is Anna Bell. I am here to see Mr Green."), ("Tom", "Is he your manager?"), ("Anna", "No, he is a customer. We have a meeting at half past nine."), ("Tom", "OK. Please sit down. Would you like a coffee?"), ("Anna", "No, thank you. Just water, please.")],
              ("Who is Mr Green?", "A customer", "A manager", "A receptionist"), ("What time is the meeting?", "9:30", "9:00", "10:30"), ("What does Anna want to drink?", "Water", "Coffee", "Tea"), ("Anna's family name is ___.", ["Bell"])),
            L("A phone number", [("Grace", "Good afternoon, City Books. This is Grace."), ("Jack", "Hi. I want to speak to Mr Lee, please."), ("Grace", "I'm sorry, he is at lunch. What is your number?"), ("Jack", "It's five, five, two, eight, one, four."), ("Grace", "Thank you. He can call you at two o'clock.")],
              ("Where is Mr Lee?", "At lunch", "At home", "In a meeting"), ("What is Jack's number? (six digits) ___", ["552814"]), ("When can Mr Lee call?", "At two o'clock", "At one o'clock", "At five o'clock"), ("What does the company sell?", "Books", "Food", "Phones")),
        ],
        [
            L("My working day", [("Priya", "Hi, I'm Priya. I work in a bank in London. I start work at eight o'clock and I finish at four. I go to work by bus because I don't have a car. I have lunch with my friend Sara at twelve. On Fridays I work at home.")],
              ("Where does Priya work?", "In a bank", "In a shop", "In a hotel"), ("What time does she finish?", "At four", "At eight", "At twelve"), ("She goes to work by ___.", ["bus"]), ("When does she work at home?", "On Fridays", "On Mondays", "Every day")),
            L("Buying office things", [("Liam", "Good morning. How much are these pens?"), ("Anna", "They are three pounds a box."), ("Liam", "Great. I would like four boxes, please. And do you have notebooks?"), ("Anna", "Yes. They are next to the door. The blue ones are five pounds."), ("Liam", "I'll take one blue notebook, please.")],
              ("How much is one box of pens?", "£3", "£4", "£5"), ("How many boxes does Liam want?", "Four", "Three", "One"), ("Where are the notebooks?", "Next to the door", "Under the desk", "Behind the pens"), ("What colour is his notebook? ___", ["blue"])),
        ],
    ],
    "reading": [
        [
            R("New person in the team", "Hi everyone,\n\nThis is Marco Rossi. He is from Italy and he is our new driver. Marco starts on Monday. He speaks Italian, English and a little French. His desk is in room 6, near the window. Marco likes football and cooking.\n\nPlease come and say hello on Monday at 10. There is cake!\n\nHelen", ("What is Marco's job?", "Driver", "Cook", "Teacher"), ("When does he start?", "On Monday", "Today", "On Friday"), ("How many languages does he speak?", "Three", "Two", "One"), ("Where is his desk?", "Near the window", "Near the door", "In room 10"), ("What can people eat on Monday? ___", ["cake"])),
            G(("My manager ___ from Spain.", "is", "are", "am"), ("We ___ work on Sundays.", "don't", "doesn't", "aren't"), ("The meeting is ___ Tuesday.", "on", "in", "at"), ("Can you help ___, please?", "me", "I", "my"), ("I have ___ email from the bank.", "an", "a", "two")),
        ],
        [
            R("Office rules", "Welcome to Star House!\n\nThe office opens at 7:30 and closes at 6:30.\nPlease wear your name card.\nYou can eat in the kitchen, but you cannot eat at your desk.\nThe car park is behind the building. It is free.\nIs there a problem with your computer? Call David on 204.", ("What time does the office close?", "6:30", "7:30", "2:04"), ("Where can you eat?", "In the kitchen", "At your desk", "In the car park"), ("How much is the car park?", "It is free", "£2", "£4"), ("Who helps with computers? ___", ["David"]), ("Where is the car park?", "Behind the building", "Under the building", "In front of the building")),
            G(("___ you like your job?", "Do", "Does", "Are"), ("There ___ a printer in this room.", "is", "are", "have"), ("Sam and Lucy are here. ___ are new.", "They", "We", "He"), ("How ___ is this desk? It is £90.", "much", "many", "old"), ("She ___ to work by train every day.", "goes", "go", "going")),
        ],
    ],
    "exam": [
        {
            "listening": [
                L("The new office", [("Anna", "Where is the new office, Tom?"), ("Tom", "It's in Park Street, near the station."), ("Anna", "Is it big?"), ("Tom", "No, it's small. There are six desks and one meeting room. But the kitchen is very nice!"), ("Anna", "When do we start there?"), ("Tom", "On the third of May.")],
                  ("Where is the new office?", "Near the station", "Near the park", "Near the bank"), ("How many desks are there?", "Six", "One", "Three"), ("What does Tom like?", "The kitchen", "The meeting room", "The street"), ("They start there in the month of ___.", ["May"])),
                L("A message for Jack", [("Grace", "Hi Jack, it's Grace. I am on the train and it is late. Can you open the shop today? The key is in the red box in my office. Mrs King comes at nine with the bread. Please give her fifty dollars. Thank you!")],
                  ("Where is Grace?", "On the train", "In her office", "In the shop"), ("Where is the key?", "In a box", "On a desk", "In a bag"), ("What does Mrs King bring?", "Bread", "Money", "A key"), ("How many dollars does she get? ___", ["50", "fifty"])),
            ],
            "reading": [
                R("A job in a hotel", "THE BLUE HOTEL needs a receptionist.\n\nDo you like people? Do you speak English and one more language? Come and work with us!\n\nWork: Wednesday to Sunday, 2 pm to 10 pm\nMoney: £13 an hour\nYou get a free dinner every day.\n\nSend an email to Ms Young: jobs@bluehotel.example. Please do not call.", ("What is the job?", "Receptionist", "Cook", "Cleaner"), ("Which day is free?", "Monday", "Friday", "Sunday"), ("What time does work start?", "2 pm", "10 pm", "1 pm"), ("What is free?", "Dinner", "A room", "Breakfast"), ("How do you ask for the job?", "By email", "By phone", "At the hotel")),
                G(("I ___ a new laptop.", "have", "has", "am"), ("___ is your office? In Leeds.", "Where", "When", "Who"), ("This is Ben and this is ___ desk.", "his", "he", "him"), ("Look! The boss ___ talking on the phone.", "is", "does", "has"), ("The shop is open ___ 9 to 5.", "from", "at", "on")),
            ],
            "writing": [
                W("E-mail", 25, "You are new in a company. Write an email to your team.\n- Say your name and where you are from.\n- Say what your job is.\n- Say what you like.", "Hello everyone,\n\nMy name is Lina and I am from Morocco. I am the new assistant in the sales team. I like music and swimming.\n\nSee you on Monday!\nLina"),
                W("Lettre courte", 40, "A customer, Mr Hill, wants to visit your office. Write a short letter.\n- Say when he can come.\n- Say where the office is.\n- Say how he can travel there.\n- Say who he can call.", "Dear Mr Hill,\n\nThank you for your email. You can visit our office on Tuesday at 10 o'clock. Our office is at 12 Bridge Street, near the station. You can come by train or by bus. The number 8 bus stops in front of the building. If you have a problem, please call Emma on 555 210.\n\nBest regards,\nPaul Martin"),
            ],
            "speaking": {"interview": ["What is your name and where do you live?", "What is your job, or what do you study?", "What time do you start work or school?", "What do you like doing at the weekend?"], "read": ["The meeting is in room five.", "My phone number is two, zero, four, nine.", "We open at nine and close at six."], "talk": "Talk about your working day or school day. Say when you start, what you do and who you work with.", "chart": chart("How people come to work", "", [("Bus", 12), ("Car", 8), ("Bike", 4)], "Talk about the chart. How many people come by bus, by car and by bike?"), "discuss": ["Do you like working with other people?", "Is your office or school big or small?", "What do you have on your desk?"]},
        },
        {
            "listening": [
                L("Lunch plans", [("Jack", "Hi Priya. Are you free for lunch today?"), ("Priya", "Sorry, I have a meeting at twelve. What about tomorrow?"), ("Jack", "Tomorrow is good. There is a new Indian restaurant in Mill Road."), ("Priya", "I love Indian food! What time?"), ("Jack", "One o'clock?"), ("Priya", "Perfect. My sister is here tomorrow. Can she come too?"), ("Jack", "Of course!")],
                  ("Why is Priya not free today?", "She has a meeting", "She is ill", "She is at home"), ("When do they eat together?", "Tomorrow at one", "Today at one", "Tomorrow at twelve"), ("What food do they eat?", "Indian", "Italian", "Chinese"), ("Who comes with Priya? Her ___.", ["sister"])),
                L("Shop information", [("Anna", "Good morning, everyone. Welcome to Hill's. Today, all bags are twenty pounds. Shoes are on the first floor, and coats are on the second floor. Our café is closed today, but you can buy drinks near the main door. The shop closes at seven.")],
                  ("How much are the bags?", "£20", "£12", "£7"), ("What is on the second floor?", "Coats", "Shoes", "Bags"), ("What is closed today?", "The café", "The main door", "The first floor"), ("The shop closes at ___.", ["7", "seven", "7 pm", "seven o'clock"])),
            ],
            "reading": [
                R("Emails about a trip", "Hi Ben,\nOur flight to Berlin is on Thursday at 8:15. Let's meet at the airport at 6:30. Your ticket is on your desk. It is cold in Berlin, so bring a coat.\nMaya\n\nHi Maya,\nThanks! I live near the airport, so I can walk. Do we have a hotel?\nBen\n\nHi Ben,\nYes, the Hotel Adler. It is next to the client's office.\nMaya", ("What time do they meet?", "6:30", "8:15", "8:30"), ("Where is Ben's ticket?", "On his desk", "At the airport", "At the hotel"), ("How does Ben go to the airport?", "On foot", "By taxi", "By train"), ("What is next to the hotel?", "The client's office", "The airport", "Ben's house"), ("What does Ben need to bring? A ___.", ["coat"])),
                G(("Paul ___ like coffee.", "doesn't", "don't", "isn't"), ("These ___ are from the client.", "letters", "letter", "a letter"), ("My birthday is ___ June.", "in", "on", "at"), ("___ does she work? At the bank.", "Where", "What", "Who"), ("I can ___ three languages.", "speak", "speaks", "speaking")),
            ],
            "writing": [
                W("E-mail", 25, "You cannot come to work today. Write an email to your manager, Sue.\n- Say why.\n- Say when you can come back.\n- Say thank you.", "Hi Sue,\n\nI am sorry, but I cannot come to work today. I am ill and I am in bed. I can come back on Thursday morning. My phone is on. Thank you!\n\nOmar"),
                W("Lettre courte", 40, "Write a short letter to a new customer about your shop.\n- Say what you sell.\n- Say when you are open.\n- Say where you are.\n- Ask the customer to visit you.", "Dear Mrs Lane,\n\nMy name is Karim and I have a computer shop in Green Street. We sell laptops, phones and printers. We are open from Monday to Saturday, from 9 to 6. The shop is next to the post office. We have good prices this month. Please come and visit us! We can help you.\n\nBest regards,\nKarim"),
            ],
            "speaking": {"interview": ["What is your family name? How do you spell it?", "Where are you from?", "How do you go to work or school?", "What food do you like?"], "read": ["Please sit down and have a coffee.", "The bank is next to the station.", "Can you send me an email today?"], "talk": "Talk about your office, school or home. Say where it is, what is in it and what you like about it.", "chart": chart("Coffees sold today", "", [("Morning", 30), ("Afternoon", 18), ("Evening", 6)], "Talk about the chart. When do people buy a lot of coffee? When do they buy a little?"), "discuss": ["What time do you have lunch?", "Do you write many emails?", "Who do you talk to every day?"]},
        },
    ],
}
