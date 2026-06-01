#Allowed Options.

VALID_TONES = [
    "Professional",
    "Inspirational",
    "Humorous",
    "Funny",
    "Angry",
    "Sad"
]

VALID_LENGTHS = [
    "Short (100–150 words)",
    "Medium (200–300 words)",
    "Long (400–500 words)"
]

VALID_FRAMEWORKS = [
    "AIDA (Attention, Interest, Desire, Action)",
    "PAS (Problem, Agitate, Solution)",
    "Storytelling",
    "Listicle",
    "How-to / Tips",
    "None",
]


#Function -> Topic Input
def get_topic():

    while True:

        topic = input("Enter your topic: ").strip()

        #Agar topic empty nahi hai
        if topic:
            return topic

        else:
            print("Topic cannot be empty.")


#Function -> Tone Input
def get_tone():

    print("\nAvailable Tones:\n")

    for index, value in enumerate(VALID_TONES):
        print(f"{index + 1} -> {value}")

    while True:

        try:
            choice = int(input("\nEnter tone number: "))

            #Valid Range Check
            if 1 <= choice <= len(VALID_TONES):
                return VALID_TONES[choice - 1]

            else:
                print("Invalid tone number.")

        except ValueError:
            print("Please enter numbers only.")


#Function -> Audience Input
def get_target_audience():

    while True:

        audience = input("Enter your target audience: ").strip()

        if audience:
            return audience

        else:
            print("Audience cannot be empty.")


#Function -> Post Length Input
def get_post_length():

    print("\nAvailable Lengths:\n")

    for index, value in enumerate(VALID_LENGTHS):
        print(f"{index + 1} -> {value}")

    while True:

        try:
            choice = int(input("\nEnter post length number: "))

            if 1 <= choice <= len(VALID_LENGTHS):
                return VALID_LENGTHS[choice - 1]

            else:
                print("Invalid length number.")

        except ValueError:
            print("Please enter numbers only.")


#Function -> Framework Input
def get_framework():

    print("\nAvailable Frameworks:\n")

    for index, value in enumerate(VALID_FRAMEWORKS):
        print(f"{index + 1} -> {value}")

    while True:

        try:
            choice = int(input("\nEnter framework number: "))

            if 1 <= choice <= len(VALID_FRAMEWORKS):
                return VALID_FRAMEWORKS[choice - 1]

            else:
                print("Invalid framework number.")

        except ValueError:
            print("Please enter numbers only.")


#Main Function -> Saare Inputs Collect Karega
def collect_inputs():

    topic = get_topic()

    tone = get_tone()

    audience = get_target_audience()

    length = get_post_length()

    framework = get_framework()


    #Dictionary Format
    inputs = {
        "topic": topic,
        "tone": tone,
        "audience": audience,
        "length": length,
        "framework": framework
    }


    #Final Inputs Show Karna
    print("\nCollected Inputs:\n")

    for key, value in inputs.items():
        print(f"{key} : {value}")

    return inputs


#Program Start Point
if __name__ == "__main__":

    collect_inputs()