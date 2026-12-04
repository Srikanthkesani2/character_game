
CHARACTERS = [
    "explorer",
    "deep_thinker",
    "clever",
    "leader",
    "creator",
    "empath"
]

QUESTIONS = [

    {
        "id": 1,
        "text": "You enter a completely unfamiliar city. What do you do first?",
        "options": [
            {"id": 1, "text": "Explore the unknown streets", "primary": "explorer", "secondary": "creator"},
            {"id": 2, "text": "Observe the surroundings carefully", "primary": "deep_thinker", "secondary": "clever"},
            {"id": 3, "text": "Find the smartest route", "primary": "clever", "secondary": "leader"},
            {"id": 4, "text": "Talk to the local people", "primary": "empath", "secondary": "leader"}
        ]
    },

    {
        "id": 2,
        "text": "Your team is facing a difficult problem. What do you do?",
        "options": [
            {"id": 1, "text": "Listen to everyone's ideas", "primary": "empath", "secondary": "leader"},
            {"id": 2, "text": "Analyze the problem deeply", "primary": "deep_thinker", "secondary": "clever"},
            {"id": 3, "text": "Suggest an unusual solution", "primary": "creator", "secondary": "clever"},
            {"id": 4, "text": "Organize the team and take charge", "primary": "leader", "secondary": "clever"}
        ]
    },

    {
        "id": 3,
        "text": "How would you prefer to spend a free weekend?",
        "options": [
            {"id": 1, "text": "Go on an unexpected adventure", "primary": "explorer", "secondary": "creator"},
            {"id": 2, "text": "Read or solve an interesting mystery", "primary": "deep_thinker", "secondary": "clever"},
            {"id": 3, "text": "Create something of my own", "primary": "creator", "secondary": "explorer"},
            {"id": 4, "text": "Spend time helping or meeting people", "primary": "empath", "secondary": "leader"}
        ]
    },

    {
        "id": 4,
        "text": "When you cannot solve a problem, what is your next move?",
        "options": [
            {"id": 1, "text": "Experiment with different approaches", "primary": "creator", "secondary": "explorer"},
            {"id": 2, "text": "Research the root cause", "primary": "deep_thinker", "secondary": "clever"},
            {"id": 3, "text": "Find a practical shortcut", "primary": "clever", "secondary": "leader"},
            {"id": 4, "text": "Ask others for their perspectives", "primary": "empath", "secondary": "deep_thinker"}
        ]
    },

    {
        "id": 5,
        "text": "You join a new group of people. What do you usually do?",
        "options": [
            {"id": 1, "text": "Start conversations with people", "primary": "empath", "secondary": "leader"},
            {"id": 2, "text": "Observe before getting involved", "primary": "deep_thinker", "secondary": "empath"},
            {"id": 3, "text": "Suggest an activity for everyone", "primary": "leader", "secondary": "creator"},
            {"id": 4, "text": "Explore different people's interests", "primary": "explorer", "secondary": "empath"}
        ]
    },

    {
        "id": 6,
        "text": "An unexpected change disrupts your plans. What do you do?",
        "options": [
            {"id": 1, "text": "Look for an exciting opportunity", "primary": "explorer", "secondary": "creator"},
            {"id": 2, "text": "Pause and understand the situation", "primary": "deep_thinker", "secondary": "clever"},
            {"id": 3, "text": "Create a backup strategy", "primary": "clever", "secondary": "leader"},
            {"id": 4, "text": "Check how everyone is affected", "primary": "empath", "secondary": "leader"}
        ]
    },

    {
        "id": 7,
        "text": "Your friend is confused about an important decision. How do you help?",
        "options": [
            {"id": 1, "text": "Listen patiently without judging", "primary": "empath", "secondary": "deep_thinker"},
            {"id": 2, "text": "Help compare the available choices", "primary": "deep_thinker", "secondary": "clever"},
            {"id": 3, "text": "Encourage them to take action", "primary": "leader", "secondary": "empath"},
            {"id": 4, "text": "Suggest a different perspective", "primary": "creator", "secondary": "explorer"}
        ]
    },

    {
        "id": 8,
        "text": "You want to learn a completely new skill. How do you begin?",
        "options": [
            {"id": 1, "text": "Start experimenting immediately", "primary": "explorer", "secondary": "creator"},
            {"id": 2, "text": "Understand the theory first", "primary": "deep_thinker", "secondary": "clever"},
            {"id": 3, "text": "Find the most efficient learning method", "primary": "clever", "secondary": "deep_thinker"},
            {"id": 4, "text": "Learn together with other people", "primary": "empath", "secondary": "leader"}
        ]
    },

    {
        "id": 9,
        "text": "You discover a mysterious clue. What interests you most?",
        "options": [
            {"id": 1, "text": "Follow the clue and investigate", "primary": "explorer", "secondary": "clever"},
            {"id": 2, "text": "Compare all the available evidence", "primary": "deep_thinker", "secondary": "clever"},
            {"id": 3, "text": "Imagine unusual explanations", "primary": "creator", "secondary": "deep_thinker"},
            {"id": 4, "text": "Talk to people who might know something", "primary": "empath", "secondary": "explorer"}
        ]
    },

    {
        "id": 10,
        "text": "Your team has lots of ideas but no direction. What do you do?",
        "options": [
            {"id": 1, "text": "Set a common goal", "primary": "leader", "secondary": "deep_thinker"},
            {"id": 2, "text": "Encourage everyone to share ideas", "primary": "empath", "secondary": "creator"},
            {"id": 3, "text": "Analyze the available resources", "primary": "deep_thinker", "secondary": "clever"},
            {"id": 4, "text": "Build a small example to test ideas", "primary": "creator", "secondary": "explorer"}
        ]
    },

    {
        "id": 11,
        "text": "Someone criticizes your work. How do you react?",
        "options": [
            {"id": 1, "text": "Ask them to explain their feedback", "primary": "deep_thinker", "secondary": "empath"},
            {"id": 2, "text": "Identify the useful parts of the feedback", "primary": "clever", "secondary": "deep_thinker"},
            {"id": 3, "text": "Use it as a chance to try something new", "primary": "creator", "secondary": "explorer"},
            {"id": 4, "text": "Create an action plan to improve", "primary": "leader", "secondary": "clever"}
        ]
    },

    {
        "id": 12,
        "text": "You receive an exciting but risky opportunity. What do you do?",
        "options": [
            {"id": 1, "text": "Research the possible risks", "primary": "deep_thinker", "secondary": "clever"},
            {"id": 2, "text": "Try a small experiment first", "primary": "explorer", "secondary": "creator"},
            {"id": 3, "text": "Plan the steps before committing", "primary": "leader", "secondary": "clever"},
            {"id": 4, "text": "Consider how it affects others", "primary": "empath", "secondary": "deep_thinker"}
        ]
    },

    {
        "id": 13,
        "text": "What makes a celebration memorable for you?",
        "options": [
            {"id": 1, "text": "Discovering a new place", "primary": "explorer", "secondary": "creator"},
            {"id": 2, "text": "Having meaningful conversations", "primary": "empath", "secondary": "deep_thinker"},
            {"id": 3, "text": "Playing games and solving puzzles", "primary": "clever", "secondary": "deep_thinker"},
            {"id": 4, "text": "Making something creative together", "primary": "creator", "secondary": "leader"}
        ]
    },

    {
        "id": 14,
        "text": "You must make a difficult group decision. What is your approach?",
        "options": [
            {"id": 1, "text": "Compare the long-term outcomes", "primary": "deep_thinker", "secondary": "clever"},
            {"id": 2, "text": "Trust an adventurous possibility", "primary": "explorer", "secondary": "creator"},
            {"id": 3, "text": "Understand everyone's preferences", "primary": "empath", "secondary": "leader"},
            {"id": 4, "text": "Choose a clear direction and act", "primary": "leader", "secondary": "clever"}
        ]
    },

    {
        "id": 15,
        "text": "How would you most like to make a difference?",
        "options": [
            {"id": 1, "text": "Discover new places and possibilities", "primary": "explorer", "secondary": "creator"},
            {"id": 2, "text": "Understand complicated questions", "primary": "deep_thinker", "secondary": "clever"},
            {"id": 3, "text": "Invent something useful", "primary": "creator", "secondary": "clever"},
            {"id": 4, "text": "Help other people grow", "primary": "empath", "secondary": "leader"}
        ]
    }
]


# Convert character associations into numerical weights

def build_question_weights():

    all_weights = []

    for question in QUESTIONS:

        option_weights = {}

        for option in question["options"]:

            weights = {character: 1 for character in CHARACTERS}

            weights[option["primary"]] = 5
            weights[option["secondary"]] = 2

            option_weights[option["id"]] = weights

        all_weights.append(option_weights)

    return all_weights


QUESTION_WEIGHTS = build_question_weights()


# Return questions without exposing internal scoring weights

def get_public_questions():

    public_questions = []

    for question in QUESTIONS:

        public_options = []

        for option in question["options"]:

            public_options.append({
                "id": option["id"],
                "text": option["text"]
            })

        public_questions.append({
            "id": question["id"],
            "text": question["text"],
            "options": public_options
        })

    return public_questions
