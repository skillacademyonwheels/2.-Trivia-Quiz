import requests


# Trivia API endpoint

url = "https://opentdb.com/api.php?amount=5&type=multiple"  # Fetch 5 questions


# Send GET request to fetch trivia questions

response = requests.get(url)


# Check if the request was successful

if response.status_code == 200:

    trivia_data = response.json()

    score = 0
    print(trivia_data["results"][1]["question"])
    print(trivia_data["results"][1]["correct_answer"])
    print(trivia_data["results"][1]["incorrect_answers"])

