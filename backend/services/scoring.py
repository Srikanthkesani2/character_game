CHARACTERS = [
    "explorer",
    "deep_thinker",
    "clever",
    "leader",
    "creator",
    "empath"
]


def calculate_scores(answers, question_weights):

    if len(answers) != len(question_weights):
        raise ValueError("Answer count does not match questions")

    totals = {character: 0 for character in CHARACTERS}

    maximum = {character: 0 for character in CHARACTERS}

    for i, answer in enumerate(answers):

        options = question_weights[i]

        if answer not in options:
            raise ValueError("Invalid answer option")

        selected = options[answer]

        for character in CHARACTERS:

            totals[character] += selected[character]

            maximum[character] += max(
                option[character] for option in options.values()
            )

    scores = {}

    for character in CHARACTERS:

        if maximum[character] == 0:
            scores[character] = 0
        else:
            scores[character] = round(
                totals[character] / maximum[character] * 100
            )

    dominant = max(scores, key=scores.get)

    return {
        "scores": scores,
        "dominant_character": dominant
    }


# Temporary example with two questions

DEMO_WEIGHTS = [
    {
        1: {"explorer": 5, "deep_thinker": 1, "clever": 1, "leader": 1, "creator": 2, "empath": 1},
        2: {"explorer": 1, "deep_thinker": 5, "clever": 2, "leader": 1, "creator": 1, "empath": 1},
        3: {"explorer": 1, "deep_thinker": 2, "clever": 5, "leader": 2, "creator": 1, "empath": 1},
        4: {"explorer": 1, "deep_thinker": 1, "clever": 1, "leader": 2, "creator": 2, "empath": 5}
    },
    {
        1: {"explorer": 4, "deep_thinker": 1, "clever": 2, "leader": 1, "creator": 3, "empath": 1},
        2: {"explorer": 1, "deep_thinker": 4, "clever": 3, "leader": 1, "creator": 2, "empath": 1},
        3: {"explorer": 1, "deep_thinker": 2, "clever": 4, "leader": 3, "creator": 1, "empath": 1},
        4: {"explorer": 1, "deep_thinker": 1, "clever": 1, "leader": 2, "creator": 2, "empath": 4}
    }
]


if __name__ == "__main__":

    answers = [1, 4]

    result = calculate_scores(answers, DEMO_WEIGHTS)

    print(result)