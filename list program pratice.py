subjects = ["English", "Math", "Science", "Computer"]
print(subjects[3])
subjects.append("Orange")
print(subjects[-1])
subjects.insert(1, "Apple")
print(subjects[-1])
print(subjects)
print (len(subjects))
subjects.pop(2)
print(subjects)


books = ["English", "Science", "Math", "Computer", "Urdu"]

# Display all books
print("Available Books:", books)

# Add a new book
books.append("History")

# Remove a book using its index
books.pop(2)

# Display updated list
print("Updated Book List:", books)
# Count total books
print("Total Books:", len(books))
activities = ["Cricket", "Football", "Race", "Badminton"]
activities.append("Basketball")
activities.pop(1)

print("Final Activities:", activities)
print("Total Activities:", len(activities))