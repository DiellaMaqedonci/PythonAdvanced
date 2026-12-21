from da import students

grades = {
    ("Dove", "English"): "A",
    ("Cameron", "Physics"): "A",
    ("Sofia", "Math"): "A"
}
dove_english = grades[("Dove", "English")]
print("Dove's grade in English is", dove_english)

grades[("Harry", "Science")] = "B"
print(grades)

keys = grades.keys()
print(keys)

#list = list(grades.keys())
#print(list)

student, subject = keys[0]
print(student, "s grade in", subject, "is", dove_english)
