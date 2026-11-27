feedback_data = {
'S_No': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
'Name': ['Ravi', 'Meera', 'Sam', 'Anu', 'Raj', 'Divya', 'Arjun', 'Kiran', 'Leela', 'Nisha'],
'Feedback': [
' Very GOOD Service!!!',
'poor support, not happy ',
'GREAT experience! will come again.',
'okay okay...',
' not BAD',
'Excellent care, excellent staff!',
'good food and good ambience!',
'Poor response and poor handling of issue',
'Satisfied. But could be better.',
'Good support... quick service.'
],
'Rating': [5, 2, 5, 3, 2, 5, 4, 1, 3, 4]
}

n = int(input("How many more feedbacks do you want to add? "))

for i in range(n):

    name = input("Enter your name: ")
    feedback = input("Enter your feedback: ")
    rating = int(input("Enter your rating (1-5): "))

    s_no = len(feedback_data['S_No']) + 1

    feedback_data['S_No'].append(s_no)
    feedback_data['Name'].append(name)
    feedback_data['Feedback'].append(feedback)
    feedback_data['Rating'].append(rating)

print("Updated Feedback Data:")
print(feedback_data)

#step 3

for i in range(len(feedback_data['Feedback'])):
    text = feedback_data['Feedback'][i]

     # Remove punctuation

    text = text.replace('.', '')
    text = text.replace(',', '')
    text = text.replace('!', '')
    text = text.replace('?', '')

    # Remove extra spaces 
    text = ' '.join(text.split())

    # Convert to lowercase
    text = text.lower()

    # Update cleaned feedback
    feedback_data['Feedback'][i] = text

print(feedback_data)

#Step 4
def count_word_in_feedbacks(word):
    count = 0

    for feedback in feedback_data['Feedback']:
        if word.lower() in feedback.lower().split():
            count += 1

    return count

print("Feedbacks containing 'good':",
      count_word_in_feedbacks("good"))

print("Feedbacks containing 'poor':",
      count_word_in_feedbacks("poor"))

print("Feedbacks containing 'excellent':",
      count_word_in_feedbacks("excellent"))


# Step 5: Final Summary & Insights

print("Final Cleaned Feedback Data:",feedback_data)

# average rating

total_rating = sum(feedback_data['Rating'])
total_feedbacks = len(feedback_data['Rating'])

average_rating = total_rating / total_feedbacks

print("Average Rating:", round(average_rating, 2))

# longest comment

longest_feedback = max(
    feedback_data['Feedback'],
    key=lambda x: len(x.split())
)

print("Longest Feedback:")
print(longest_feedback)

print("Word Count:", len(longest_feedback.split()))

# list of unique words

unique_words = set()

for feedback in feedback_data['Feedback']:
    words = feedback.split()

    for word in words:
        unique_words.add(word)

print("\nUnique Words:")
print(sorted(unique_words))

# Sort Feedbacks by Rating

sorted_feedback = sorted(
    zip(
        feedback_data['Name'],
        feedback_data['Feedback'],
        feedback_data['Rating']
    ),
    key=lambda x: x[2],
    reverse=True
)

print("Feedback Sorted by Rating:")

for name, feedback, rating in sorted_feedback:
    print(name, "-", feedback, "- Rating:", rating)
