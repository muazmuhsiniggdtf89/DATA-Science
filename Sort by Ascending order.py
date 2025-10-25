import numpy as np

data_type = [('name', 'U15'), ('class', int), ('height', float)]

students_details = [
    ('James', 5, 48.5 ), 
    ('Nail', 6, 52.5),
    ('Paul', 5, 42.10),
    ('Pit', 5, 40.11),

]

students = np.array(students_details, dtype=data_type)

print("Oiginal array:")
print(students)

print("\Sort by height:")
print(np.sort(students, order='height'))

print("\nSort by class:")
print(np.sort(students, order='class'))

print("\nSort by name:")
print(np.sort(students, order='name'))

students2 = students[students['height']>50]
