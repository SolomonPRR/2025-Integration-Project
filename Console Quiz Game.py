#   Dylan Rodman
#   This project is just a Quiz game played in the Terminal, with difficulties, randomized questions and (maybe) answers.
#   I use time.sleep() to add pauses between my messages, to make it more enjoyable to read.
#   Got some help from my dad, got lost in some of the logic.
#   I still have not added the timer, disregard when it says that in the beginning dialogue.
#   Working on implementing Written Answers.

import random
import time

# Let user get ready, maybe change terminal size or smth.
startGame = input("Type *Start* to Begin!\n\n").lower()
difficulty = None

# Questions and Answers lists are shown 5 per line to keep track of them and for ease of viewing
#Easy
easyQuestions = ["What is the most recent Nintendo Console?", "What was the name of first Sony console ever released?", "What Console was the first to have the game *Super Mario*?", "What were the names of the PlayStation VR Headsets?", "What company owns Xbox?",
                  "What are consoles mostly used for?", "When you purchase a Nintendo Switch 2, who owns the rights to that Nintendo Switch 2?", "What type of device to you use to operate most Consoles?", "Which one of these is a handheld console?", "Which of these consoles supports DVDs?",
                    "What is the name of the online service for Xbox consoles? (Written)", "What company created the iconic character Sonic the Hedgehog? (Written)", "What Sony console came out after the PlayStation 2? (Written)", "What Nintendo console is known for it's controller with a built-in screen? (Written)", "What Company created the Game Boy? (Written)"]

easyAnswers = [["Nintendo Switch 2", "Nintendo Wii U", "Nintendo Switch"], ["PlayStation", "Xbox", "PS One"], ["Nintendo Entertainment System (NES)", "Nintendo 64 (N64)", "Nintendo GameCube"], ["PSVR and PSVR 2", "Quest and Quest 2", "PS4VR and PS5VR"], ["Microsoft", "SEGA", "Sony"],
                ["Gaming", "Streaming", "Shopping"], ["Nintendo", "You", "The Store"], ["Controller", "Remote", "Keyboard"], ["Steamdeck", "Nintendo Wii", "Xbox 360"], ["PlayStation 4", "Nintendo Switch", "Xbox Series S"],
                  "Xbox Live", "SEGA", "PlayStation 3", "Wii U", "Nintendo"]

easyCorrect = ["Nintendo Switch 2", "PlayStation", "Nintendo Entertainment System (NES)", "PSVR and PSVR 2", "Microsoft",
                "Gaming", "Nintendo", "Controller", "Steamdeck", "PlayStation 4",
                  "Xbox Live", "SEGA", "PlayStation 3", "Wii U", "Nintendo"]

easyQuestionType = [1, 1, 1, 1, 1,
                     1, 1, 1, 1, 1,
                       2, 2, 2, 2, 2]

easyDialogue = "I see you've selected the Easy difficulty!\n\nThis should be a breeze for you, all of these questions should be general knowledge.\n"

easyTimePerQuestion = 30

#Normal
normalQuestions = ["What was the first online gaming console?", "Which Console was the first to have motion controls?", "What is the best selling console of all time?", "What was the first color portable video game system?", "What was Nintendo's first portable gaming system?",
                    "What was the first console to utilize dvd technology?", "What was SEGA's competitor of the NES?", "What console was Nintendo's biggest 'flop'?", "How many controllers can connect to a PlayStation 5 at once?", "What is the max resolution supported by the Nintendo Switch while docked?",
                      "What is the name of the Nintendo Switch's Online Service?", "How many USB ports are on the front of the PlayStation 5?", "What is the maximum frame rate of the PlayStation 5?", "What is the name of the PlayStation 5's innovative controller?", "What is the max resolution supported by the Nintendo Switch while handheld?",
                        "What is the name of the digital store on the Nintendo Switch?", "What is the max resolution and frame rate of the Xbox Series X?", "What is the name of the voice assistant on Xbox Consoles?", "What was the name of the handheld console released by Nintendo in 1989?", "Which console was the first to sell over 100 million units worldwide?",
                          "What is the name of the console that first featured the character Sonic the Hedgehog? (Written, *Company Console*)", "What Console is known for featuring Halo? (Written)", "What was the next Nintendo Console released after the Nintendo 64? (Written)", "Which Sony console was first known for its innovative controller with a built-in microphone? (Written)", "What console featured the game *Super Mario Odyssey*? (Written, *Company Console*)",
                            "What console had *Uncharted* as one of its exclusive titles? (Written)", "What console had *Forza* as one of its exclusive titles? (Written)", "What company created the Dreamcast? (Written)", "What console first featured the character *Crash Bandicoot*? (Written)", "What Sony console featured controllers with built-in cameras? (Written)"]

normalAnswers = [["Sega Dreamcast", "Nintendo Wii", "Sony PlayStation 2"], ["Nintendo Wii", "Nintendo DS", "Nintendo Switch"], ["Sony PlayStation 2", "Nintendo Switch", "Microsoft Xbox 360"], ["Atari Lynx", "Neo Geo Pocket Color", "Nintendo Gameboy Color"], ["Game & Watch", "NES Portable", "Gameboy"],
                  ["Sony PlayStation 2", "Nintendo GameCube", "Microsoft Xbox"], ["SEGA Master System", "SEGA Dreamcast", "SEGA Jupiter"], ["Virtual Boy", "Super Nintendo", "Wii U"], ["4", "2", "8"], ["1080p", "720p", "4K"],
                    ["Nintendo Switch Online", "Nintendo Network", "Switch Play"], ["2", "1", "3"], ["60 fps", "120 fps", "100 fps"], ["DualSense", "DualShock", "DualStick"], ["720p", "240p", "480p"],
                      ["Nintendo eShop", "Nintendo Marketplace", "Nintendo Store"], ["4K at 120 fps", "1080p at 60 fps", "4K at 60 fps"], ["Cortana", "Xbox Assist", "Cortona"], ["Game Boy", "Nintendo DS", "Game Boy Advance"], ["PlayStation", "Xbox 360", "Nintendo 64"],
                        "SEGA Genesis", "Xbox", "GameCube", "PlayStation 2", "Nintendo Switch",
                          "PlayStation 4", "Xbox Series X", "SEGA", "PlayStation", "PlayStation 2"]

normalCorrect = ["Sega Dreamcast", "Nintendo Wii", "Sony PlayStation 2", "Atari Lynx", "Game & Watch",
                  "Sony PlayStation 2", "SEGA Master System", "Virtual Boy", "4", "1080p",
                    "Nintendo Switch Online", "2", "60 fps", "DualSense", "720p",
                      "Nintendo eShop", "4K at 120 fps", "Cortana", "Game Boy", "PlayStation",
                        "SEGA Genesis", "Xbox", "GameCube", "PlayStation 2", "Nintendo Switch",
                          "PlayStation 4", "Xbox Series X", "SEGA", "PlayStation", "PlayStation 2"]

normalQuestionType = [1, 1, 1, 1, 1,
                       1, 1, 1, 1, 1,
                         1, 1, 1, 1, 1,
                           1, 1, 1, 1, 1,
                             2, 2, 2, 2, 2,
                               2, 2, 2, 2, 2]

normalDialogue = "Safe choice, choosing Normal.\n"

normalTimePerQuestion = 20

#Hard
hardQuestions = ["What was the first video game Console?", "What was the original release date of the PlayStation?", "How many units did the Nintendo DS sell?", "What game came packaged with the SEGA Genesis when it was realeased?", "Which console was originally designed to be a cd add-on for the Super Nintendo?",
                  "How many major add-ons did the SEGA Genesis Have?", "What year did the Wii release?", "What was the code name for the Wii during its development?", "The Wiimote may have been originally developed as an accessory for which Nintendo console?", "What was the original release date of the Nintendo Entertainment System (NES)?",
                    "What was the original release date of the Xbox?", "What was the original release date of the Xbox One?", "What is the standard storage capacity of the base model Xbox Series S?", "What is the name of the Xbox Series X's custom processor?", "What is the internal storage type used by the Xbox Series X?",
                      "How many Teraflops of processing power does the Xbox Series X have?", "How many floating-point operations per second is one Teraflop?", "What is the standard storage capacity of the base model PlayStation 5?", "What year was the original Nintendo Entertainment System (NES) release in North America?", "What was the best-selling video game for the Super Nintendo Entertainment System (SNES)?",
                        "What was the first home console to use CD-ROMs as its primary storage medium?", "What was the first handheld console to feature a color screen?", "What console introduced the concept of achievements in gaming?", "Which console was known for its 'Blast Processing' marketing term?", "What was the original retail price of the Atari 2600?",
                          "Which console is often credited with revitalizing the home video game market after the crash of 1983?", "Which company was the primary competitor to Nintendo in the 16-bit era?", "What innovative feature did the Sega Dreamcast introduce to console gaming?", "What was the codename for the original PlayStation during its development?", "Which console was the first to use the term 'bit' to describe its processing power?",
                            "Which console is known for its exclusive titles like The Last of Us and God of War? (Written)", "What Year was the original PlayStation released in Japan? (Written)", "What Console was the first to use a CD-ROM drive? (Written)", "Which console was known for its innovative controller with a touch screen? (Written, *Company Console*)", "What was to code name of the original Xbox? (Written)",
                              "What year did the first ever console debut? (Written)", "Which console first featured a built-in hard drive? (Written)", "What was the storage limit of the original PlayStation 3? (Written, *Number GB/MB/KB*)", "What console was the first to feature HD Graphics? (Written)", "What was the primary processor used in the Nintendo Entertainment System (NES)? (Written)",
                                "Which Console was the first to use Blu-Ray Discs for game storage? (Written)", "What was the maximum resolution supported by the original SEGA Dreamcast? (Written, NumberxNumber pixels)", "What year did the first console to feature motion-sensing technology release? (Written)", "What was the primary CPU used in the PlayStation 2? (Written)", "What was the first console to feature online multiplayer gaming? (Written, *Company Console*)",
                                  "What was the first console to feature 4K resolution? (Written)", "What is the name of the proprietary format used by the Nintendo 64 for game cartridges? (Written)", "What console was the first to feature backwards compatability with its predecessor? (Written)", "What was the maximum RAM capacity of the original PlayStation? (Written, *Number GB/MB/KB*)", "What was the first widely recognized wireless controllers, made for the Nintendo GameCube? (Written)"]

hardAnswers = [["Magnavox Odyssey", "Atari Home Pong", "Fairchild Channel F"], ["December 3rd, 1994", "July 7th, 1993", "September 9th, 1993"], ["154.02 Million", "153.10 Million", "152.63 Million"], ["Altered Beast", "Ecco the Dolphin", "Ghouls and Ghosts"], ["Sony PlayStation", "Panasonic 3DO", "SEGA Dreamcast"],
                ["2", "5", "3"], ["November 19, 2006", "November 18, 2012", "November 17, 2009"], ["Revolution", "Uprising", "Rebellion"], ["GameCube", "Super Nintendo Entertainment System (SNES)", "Nintendo 64"], ["July 15, 1993", "October 18, 1995", "September 27, 1992"],
                  ["November 15, 2001", "February 22, 2001", "March 14, 2001"], ["November 22, 2013", "September 4, 2013", "October 29, 2013"], ["512 GB", "256 GB", "1 TB"], ["AMD Zen 2", "Intel Core i7", "NVIDIA GeForce"], ["SSD", "HDD", "eMMC"],
                    ["8", "12", "4"], ["1 Trillion (10^12)", "1 Billion (10^9)", "1 Million (10^6)"], ["825 GB", "815 GB", "512 GB"], ["1985", "1987", "1986"], ["Super Mario World", "The Legend of Zelda: A Link to the Past", "Donkey Kong Country"],
                      ["Philips CD-i", "Sega Saturn", "Sony PlayStation"], ["Neo Geo Pocket Color", "Game Boy Advance", "Atari Lynx"], ["Xbox 360", "PlayStation 3", "Nintendo GameCube"], ["SEGA Genesis", "Super Nintendo", "TurboGrafx-16"], ["$199", "$299", "$149"],
                        ["Nintendo Entertainment System (NES)", "Atari 5200", "ColecoVision"], ["SEGA", "ATARI", "SONY"], ["Built-in internet connectivity", "Online multiplayer with dial-up modem", "DVD playback"], ["PlayStation X", "PSX", "Project X"], ["Atari 5200", "Intellivision", "ColecoVision"],
                            "PlayStation", "1994", "PlayStation", "Nintendo DS", "Direct X Box",
                              "1972", "Xbox", "60 GB", "Xbox 360", "Ricoh 2A03",
                                "PlayStation 3", "640x480 pixels", "2006", "Emotion Engine", "SEGA Dreamcast",
                                  "Xbox One X", "64DD", "PlayStation 2", "2 MB", "WaveBird"]

hardCorrect = ["Magnavox Odyssey", "December 3rd, 1994", "154.02 Million", "Altered Beast", "Sony PlayStation",
                "2", "November 19, 2006", "Revolution", "GameCube", "July 15, 1993",
                  "November 15, 2001", "November 22, 2013", "512 GB", "AMD Zen 2", "SSD",
                    "12", "1 Trillion (10^12)", "825 GB", "1985", "Super Mario World",
                      "Philips CD-i", "Neo Geo Pocket Color", "Xbox 360", "SEGA Genesis", "$199",
                        "Nintendo Entertainment System (NES)", "SEGA", "Built-in internet connectivity", "PlayStation X", "Atari 5200",
                          "PlayStation", "1994", "PlayStation", "Nintendo DS", "Direct X Box",
                            "1972", "Xbox", "60 GB", "Xbox 360", "Ricoh 2A03",
                              "PlayStation 3", "640x480 pixels", "2006", "Emotion Engine", "SEGA Dreamcast",
                                "Xbox One X", "64DD", "PlayStation 2", "2 MB", "WaveBird"]

hardQuestionType = [1, 1, 1, 1, 1,
                     1, 1, 1, 1, 1,
                       1, 1, 1, 1, 1,
                         1, 1, 1, 1, 1,
                           1, 1, 1, 1, 1,
                             1, 1, 1, 1, 1,
                               2, 2, 2, 2, 2,
                                 2, 2, 2, 2, 2,
                                   2, 2, 2, 2, 2,
                                     2, 2, 2, 2, 2]

hardDialogue = "You think you're smart huh? Hard it is!\n"

hardTimePerQuestion = 10

# Post-Answer Flavor Text
incorrectResponses = ["Nope, that's wrong. The answer was", "Ooh, so close! It was actually", "That's not right. The correct answer was", "Not quite. The answer was", "Nice try. The answer was actually", "Too bad. The actual answer was", "That's not it. It was", "That was a good attempt, but the answer was"]
correctResponses = ["Correct!", "That's Right!", "Good Job!", "You Got It!", "Great!", "Super!", "Keep It Up!", "Congrats!"]

# Quiz Function; to shorten code.
def Quiz(difficultyDialogue, difficultyQuestions, difficultyAnswers, difficultyCorrect, difficultyQuestionType, difficultyTimePerQuestion):

    # Setup
    maxScore = len(difficultyQuestions)
    score = 0
    timeUp = False
    qStart = None
    qEnd = None
    print(difficultyDialogue)
    time.sleep(2.5)

    # Pull all the information for the current question and apply it to variables
    for i in range(len(easyQuestions)):
        selectNext = random.randint(0, len(easyQuestions) - 1)
        currentQuestion = difficultyQuestions[selectNext]
        currentAnswers = difficultyAnswers[selectNext]
        correctAnswer = difficultyCorrect[selectNext]
        questionType = difficultyQuestionType[selectNext]

        # Shuffle the answers to make memorization harder
        if questionType == 1:
            random.shuffle(currentAnswers)

        # Remove the question from the array so that it won't appear again.
        difficultyAnswers.pop(selectNext)
        difficultyQuestions.pop(selectNext)
        difficultyCorrect.pop(selectNext)
        difficultyQuestionType.pop(selectNext)

        # Question Type Split
        if questionType == 1:
            # Print the question
            print("\n" + currentQuestion + "\n")
            time.sleep(2)

            # Print the answers
            for x in range(len(currentAnswers)):
                # Check what letter holds the correct answer and assign it to a variable
                if currentAnswers[x] == correctAnswer:
                    correctLetter = chr(65 + x)
                print("    " + chr(65 + x) + " - ", end='')
                print(currentAnswers[x] + "\n")
                time.sleep(0.5)

            # Get User Answewr after everything has been printed
            qStart = time.time()
            submittedAnswer = input()
            qEnd = time.time()

            if qEnd - qStart > difficultyTimePerQuestion:
                timeUp = True

            print("\n") # Spacing

            # If answer is Correct, print a random dialogue and increment score
            if submittedAnswer.lower() == correctLetter.lower() and timeUp == False:
                print(correctResponses[random.randint(0, len(correctResponses) - 1)] + "\n")
                score += 1
                time.sleep(2)
            elif timeUp == True:
                print("You ran out of time, the correct answer was", f"{correctAnswer}.\n")
                time.sleep(2)
                timeUp = False
                qStart = None
                qEnd = None
            # If answer is Incorrect, print a random dialogue and move on
            else:
                print(incorrectResponses[random.randint(0, len(incorrectResponses) - 1)], f"{correctAnswer}.\n")
                time.sleep(2)
                timeUp = False
                qStart = None
                qEnd = None
        elif questionType == 2:

            # Print Question
            print("\n" + currentQuestion + "\n")
            time.sleep(2)

            # Not Multiple Choice so no need to find the correct letter.
            submittedAnswer = input()
            print("\n") # Spacing
            
            # Same as before
            if submittedAnswer.lower() == correctAnswer.lower():
                print(correctResponses[random.randint(0, len(correctResponses) - 1)] + "\n")
                score += 1
                time.sleep(2)
            else:
                print(incorrectResponses[random.randint(0, len(incorrectResponses) - 1)], f"{correctAnswer}.\n")

    # When Quiz is fully finished, show score and end.
    print("That's the end of the quiz!")
    time.sleep(2)
    print(f"Your score was {score}/{maxScore}.")
    time.sleep(2)
    print("Thanks for playing!")

while startGame != "start":
    startGame = input("Keep Trying! I'm sure you can type *Start*!\n\n")

if startGame == "start": #Yapping
    print("\nHello! Welcome To The Console Quiz!\n")
    time.sleep(2.5)
    print("Here's how to play:\n")
    time.sleep(2)
    print("I'm going to ask you a series of timed questions about Consoles.\n")
    time.sleep(5)
    print("Your goal is to answer with the letter assigned to your answer within the time limit.\n")
    time.sleep(5.5)
    print("If the question has (Written) after it, you must type out the response. Every difficulty has some of these.\n")
    time.sleep(6.5)
    print("Some of the (Written) questions will also ask for a specific format for a response, shown as *Company Console*.\n")
    time.sleep(6.5)
    print("An example of this is *Nintendo Switch*, the Company Name, then the Console Name. Only do this for the questions that ask it.\n")
    time.sleep(7)
    print("Keep in mind, inputting anything other than one of the available options will result in an incorrect answer.\n")
    time.sleep(6.5)
    print("I know you might not have the most extensive knowledge on Consoles, so I'll give you a choice of difficulty, which will also act as an example of the questions to come.\n")
    time.sleep(7.5)
    print("Now, how hard would you like this quiz to be? (Normal is the default if you input incorrectly)\n")
    time.sleep(4)

    # Difficulty Choices
    print(f"    A - Easy ({len(easyQuestions)} Questions, {easyTimePerQuestion} Seconds per Question)\n")
    time.sleep(0.5)
    print(f"    B - Normal ({len(normalQuestions)} Questions, {normalTimePerQuestion} Seconds per Question)\n")
    time.sleep(0.5)
    print(f"    C - Hard ({len(hardQuestions)} Questions, {hardTimePerQuestion} Seconds per Question)\n")
    time.sleep(0.5)
    difficulty = input().lower()
    print("\n")

# Easy Difficulty
if difficulty == "a":
    Quiz(easyDialogue, easyQuestions, easyAnswers, easyCorrect, easyQuestionType, easyTimePerQuestion)

# Hard Difficulty
elif difficulty == "c":
    Quiz(hardDialogue, hardQuestions, hardAnswers, hardCorrect, hardQuestionType, hardTimePerQuestion)

# Normal Difficulty
else:
    Quiz(normalDialogue, normalQuestions, normalAnswers, normalCorrect, normalQuestionType, normalTimePerQuestion)
