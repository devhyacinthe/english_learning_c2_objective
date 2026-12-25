from ._helpers import G, L

CONTENT = {
    "listening": [
        {"level": "A1", **L("A visitor", [("Anna", "Good morning. My name is Anna Reed. I have a meeting with Mr Shah at ten o'clock."), ("Tom", "Good morning, Ms Reed. Mr Shah is in room four, on the second floor.")],
            ("What time is the meeting?", "Ten o'clock", "Two o'clock", "Four o'clock"),
            ("Where is Mr Shah?", "In room four", "At reception", "In room ten"))},
        {"level": "A2", **L("A delivery problem", [("Grace", "Hi, it's Grace from the Leeds office. We ordered twenty chairs last week, but only fifteen arrived this morning. We don't need them today, but we have a big event on Friday. Could you send the others by Thursday, please?")],
            ("How many chairs are missing?", "Five", "Fifteen", "Twenty"),
            ("When does Grace need the chairs?", "By Thursday", "Today", "Next week"))},
        {"level": "B1", **L("Changing the training day", [("Jack", "Did you book the trainer for the twelfth?"), ("Priya", "I tried to, but she's already working that day. She offered the fourteenth or the nineteenth."), ("Jack", "The fourteenth is the audit, so nobody will be free."), ("Priya", "That's what I thought. I'll confirm the other date, then. The only problem is that the big room is taken, so we'll have to split into two groups.")],
            ("Which date will they choose?", "The nineteenth", "The fourteenth", "The twelfth"),
            ("Why will there be two groups?", "The large room is not available", "The trainer prefers small classes", "Some staff are busy with the audit"))},
        {"level": "B2", **L("Reviewing a supplier", [("Tom", "On paper, the new supplier is twelve per cent cheaper. But once you add the cost of the returns, we're barely saving anything."), ("Anna", "True, although the return rate has halved since March. I'd rather not switch again just as they're getting it right."), ("Tom", "Fair enough. Let's give them until the end of the quarter, but I want a clear target in writing.")],
            ("What is Tom's concern about the supplier?", "Returned goods cancel out most of the savings", "Its prices have risen since March", "It refuses to sign a contract"),
            ("What do they agree to do?", "Continue for now, with a written target", "Look for another supplier immediately", "Ask for a twelve per cent discount"))},
        {"level": "C1", **L("A strategy briefing", [("Liam", "People keep asking me whether the pilot was a success, and I find myself hesitating. The numbers were flattering, certainly. But we ran it with our most enthusiastic team, in our easiest market, with twice the usual support. What we've proved is that it can work under ideal conditions. Whether it survives contact with an ordinary Tuesday in an understaffed branch is another matter entirely.")],
            ("What is the speaker's view of the pilot results?", "They may not be repeated in normal conditions", "They were calculated incorrectly", "They show the project should be cancelled"),
            ("What does 'an ordinary Tuesday' represent?", "Typical working conditions", "The planned launch date", "A quiet trading period"))},
        {"level": "C2", **L("Remarks at a conference", [("Anna", "We are forever being told that failure is a gift. It is a charming notion, and one advanced, I notice, almost exclusively by people whose failures were followed by a second round of funding. For the rest, failure is seldom a seminar. It is a letter from the bank. None of which is to say that nothing can be learned from it, only that the lesson is rarely free, and that those who praise it loudest have generally had someone else settle the bill.")],
            ("What is the speaker's main criticism?", "Failure is praised mostly by those who were protected from its costs", "Companies do not analyse their failures carefully enough", "Investors are too willing to fund failing businesses"),
            ("What does she concede?", "That failure can teach something", "That failure is usually beneficial", "That banks treat failed founders fairly"))},
    ],
    "reading": [
        {"level": "A1", **G(("She ___ in an office in Paris.", "works", "work", "working"), ("There ___ three computers on the desk.", "are", "is", "be"))},
        {"level": "A2", **G(("We ___ the client yesterday afternoon.", "met", "meet", "have met"), ("This printer is ___ than the old one.", "faster", "more fast", "fastest"))},
        {"level": "B1", **G(("If the train is late, I ___ you.", "will call", "called", "would have called"), ("She has worked here ___ 2019.", "since", "for", "from"))},
        {"level": "B2", **G(("The report ___ by the time the board met.", "had been finished", "has finished", "was finishing"), ("He denied ___ the confidential file.", "sending", "to send", "send"))},
        {"level": "C1", **G(("Not until the audit ___ the scale of the problem.", "did we realise", "we realised", "we did realise"), ("The merger was called off, ___ to the relief of the staff.", "much", "very", "so"))},
        {"level": "C2", **G(("The chairman's apology rang ___, given that he had profited from the affair.", "hollow", "empty", "vacant", "blank"), ("Were it not ___ her intervention, the talks would have collapsed.", "for", "by", "from", "with"))},
    ],
}
