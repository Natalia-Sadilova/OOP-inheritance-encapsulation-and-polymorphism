class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
    
    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка: это не лектор'
        if course not in self.courses_in_progress:
            return 'Ошибка: студент не изучает этот курс'
        if course not in lecturer.courses_attached:
            return 'Ошибка: лектор не ведет этот курс'
        if not (0 <= grade <= 10):
            return 'Ошибка: оценка должна быть от 0 до 10'
        
        if hasattr(lecturer, 'grades'):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            lecturer.grades = {course: [grade]}
        
        return None
    
    def __str__(self):
        avg_grade = self._calculate_avg_grade()
        courses_in_progress = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'Нет курсов'
        finished_courses = ', '.join(self.finished_courses) if self.finished_courses else 'Нет завершенных курсов'
        
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_grade:.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")
    
    def _calculate_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0
    
    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_avg_grade() < other._calculate_avg_grade()
    
    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_avg_grade() <= other._calculate_avg_grade()
    
    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_avg_grade() == other._calculate_avg_grade()
    
    def __ne__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_avg_grade() != other._calculate_avg_grade()
    
    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_avg_grade() > other._calculate_avg_grade()
    
    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_avg_grade() >= other._calculate_avg_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
    
    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
    
    def __str__(self):
        avg_grade = self._calculate_avg_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_grade:.1f}")
    
    def _calculate_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0
    
    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_avg_grade() < other._calculate_avg_grade()
    
    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_avg_grade() <= other._calculate_avg_grade()
    
    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_avg_grade() == other._calculate_avg_grade()
    
    def __ne__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_avg_grade() != other._calculate_avg_grade()
    
    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_avg_grade() > other._calculate_avg_grade()
    
    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_avg_grade() >= other._calculate_avg_grade()

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
    
    def rate_hw(self, student, course, grade):
        if not isinstance(student, Student):
            return 'Ошибка: это не студент'
        if course not in self.courses_attached:
            return 'Ошибка: проверяющий не закреплен за этим курсом'
        if course not in student.courses_in_progress:
            return 'Ошибка: студент не изучает этот курс'
        if not (0 <= grade <= 10):
            return 'Ошибка: оценка должна быть от 0 до 10'
        
        if course in student.grades:
            student.grades[course] += [grade]
        else:
            student.grades[course] = [grade]
        
        return None

# Функция для подсчета средней оценки за домашние задания по всем студентам в рамках конкретного курса
def calculate_avg_hw_grade(students, course_name):
    total_grades = []
    for student in students:
        if course_name in student.grades:
            total_grades.extend(student.grades[course_name])
    
    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)

# Функция для подсчета средней оценки за лекции всех лекторов в рамках курса
def calculate_avg_lecture_grade(lecturers, course_name):
    total_grades = []
    for lecturer in lecturers:
        if course_name in lecturer.grades:
            total_grades.extend(lecturer.grades[course_name])
    
    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)

# Создаем экземпляры классов
# Проверяющие
reviewer1 = Reviewer('Петр', 'Петров')
reviewer2 = Reviewer('Анна', 'Смирнова')

# Лекторы
lecturer1 = Lecturer('Ирина', 'Богачева')
lecturer2 = Lecturer('Мария', 'Сидорова')

# Студенты
student1 = Student('Наталья', 'Садилова', 'Ж')
student2 = Student('Алексей', 'Труфанов', 'М')

# Настраиваем курсы
student1.courses_in_progress = ['Python', 'Git']
student1.finished_courses = ['Введение в программирование']
student2.courses_in_progress = ['Python', 'Java']
student2.finished_courses = ['Математика']

lecturer1.courses_attached = ['Python', 'Git']
lecturer2.courses_attached = ['Python', 'Java']

reviewer1.courses_attached = ['Python', 'Git']
reviewer2.courses_attached = ['Python', 'Java']

# Вызываем все методы
print("=== ТЕСТИРОВАНИЕ МЕТОДОВ ===")

# Проверяющие оценивают домашние задания
print("\n1. Проверяющие оценивают ДЗ:")
print(reviewer1.rate_hw(student1, 'Python', 9))
print(reviewer1.rate_hw(student1, 'Python', 10))
print(reviewer1.rate_hw(student1, 'Git', 8))
print(reviewer2.rate_hw(student2, 'Python', 7))
print(reviewer2.rate_hw(student2, 'Java', 9))
print(reviewer1.rate_hw(student2, 'Python', 8))  # Ошибка - reviewer1 не закреплен за Java

# Студенты оценивают лекции
print("\n2. Студенты оценивают лекции:")
print(student1.rate_lecture(lecturer1, 'Python', 10))
print(student1.rate_lecture(lecturer1, 'Git', 9))
print(student2.rate_lecture(lecturer1, 'Python', 8))
print(student2.rate_lecture(lecturer2, 'Python', 9))
print(student2.rate_lecture(lecturer2, 'Java', 10))
print(student1.rate_lecture(lecturer2, 'Java', 7))  # Ошибка - студент не изучает Java

# Тестируем магические методы __str__
print("\n3. Тестирование __str__:")
print("--- Reviewer 1 ---")
print(reviewer1)
print("\n--- Reviewer 2 ---")
print(reviewer2)
print("\n--- Lecturer 1 ---")
print(lecturer1)
print("\n--- Lecturer 2 ---")
print(lecturer2)
print("\n--- Student 1 ---")
print(student1)
print("\n--- Student 2 ---")
print(student2)

# Тестируем сравнение
print("\n4. Тестирование сравнения:")
print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
print(f"student1 == student2: {student1 == student2}")
print(f"lecturer1 <= lecturer2: {lecturer1 <= lecturer2}")
print(f"student1 >= student2: {student1 >= student2}")

# Тестируем функции для подсчета средних оценок
print("\n5. Средние оценки по курсам:")
students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

python_avg_hw = calculate_avg_hw_grade(students_list, 'Python')
python_avg_lecture = calculate_avg_lecture_grade(lecturers_list, 'Python')
git_avg_hw = calculate_avg_hw_grade(students_list, 'Git')
java_avg_lecture = calculate_avg_lecture_grade(lecturers_list, 'Java')

print(f"Средняя оценка за ДЗ по Python: {python_avg_hw:.1f}")
print(f"Средняя оценка за лекции по Python: {python_avg_lecture:.1f}")
print(f"Средняя оценка за ДЗ по Git: {git_avg_hw:.1f}")
print(f"Средняя оценка за лекции по Java: {java_avg_lecture:.1f}")

# Выводим все оценки для наглядности
print("\n6. Все оценки для проверки:")
print(f"Оценки студента1: {student1.grades}")
print(f"Оценки студента2: {student2.grades}")
print(f"Оценки лектора1: {lecturer1.grades}")
print(f"Оценки лектора2: {lecturer2.grades}")