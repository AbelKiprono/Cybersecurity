import wolframalpha
# Prompt the user for a question
question = input('Question: ')

# Wolfram Alpha App ID (replace with your own App ID if needed)
app_id = 'U5HXGG-79KT69H58Q'

# Initialize the Wolfram Alpha client
client = wolframalpha.Client(app_id)

# Query the user's question
res = client.query(question)

# Extract and print the answer from the results
try:
    answer = next(res.results).text
    print("Answer:", answer)
except StopIteration:
    print("Sorry, I couldn't find an answer.")