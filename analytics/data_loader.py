import csv


class DataLoader:

    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):

        print("Loading data...")

        try:

            with open(self.filename, "r", encoding="utf-8") as file:

                reader = csv.DictReader(file)

                self.students = list(reader)

            print("Data loaded successfully")

        except FileNotFoundError:

            print("File not found")

        except Exception as e:

            print(e)

    def preview(self):

        print("\nFirst 5 rows:")

        for student in self.students[:5]:

            print(
                student["student_id"],
                student["country"],
                student["GPA"]
            )