import requests


# Trivia API endpoint

url = "https://opentdb.com/api.php?amount=5&type=multiple"  # Fetch 5 questions


# Send GET request to fetch trivia questions

response = requests.get(url)


# Check if the request was successful

if response.status_code == 200:

    trivia_data = response.json()
    score = 0

    # Loop through each trivia question
    for i,questions in enumerate(trivia_data["results"]):
        print(f"Q.no: {i+1} - {questions["question"]}")
        options = questions["incorrect_answers"] + [questions["correct_answer"]]
        options = sorted(options)
        for j,option in enumerate(options) :
            print(f"{j+1}. {option}")
        user_answer = input("Your answer (1/2/3/4): ")
        if options[int(user_answer)-1] == questions["correct_answer"]:
            score += 1
            print("Correct! and your Score is: ", score)
            
        else:
            print(f"Wrong! The correct answer was: {questions['correct_answer']}")
        print("\n")
    print(f"Your final score: {score}/{len(trivia_data['results'])}")

else:
    print("Failed to retrieve trivia questions.")