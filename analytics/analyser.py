class DataAnalyser:

    def __init__(self, students):

        self.students = students
        self.result = {}

    def analyse(self):

        print("Not implemented")

    def print_results(self):

        for key, value in self.result.items():

            print(key, ":", value)

    def __str__(self):

        return f"DataAnalyser: {len(self.students)} students"


class CountryAnalyser(DataAnalyser):

    def __init__(self, students):

        super().__init__(students)

    def analyse(self):

        countries = []

        for student in self.students:

            countries.append(student["country"])

        country_counts = {}

        for country in countries:

            if country in country_counts:

                country_counts[country] += 1

            else:

                country_counts[country] = 1

        top_3 = sorted(
            country_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )[:3]

        self.result = {
            "total_students": len(self.students),
            "total_countries": len(country_counts),
            "top_3": top_3,
            "all_countries": country_counts
        }

    def print_results(self):

        print("\nCOUNTRY ANALYSIS REPORT")

        super().print_results()

    def __str__(self):

        return f"CountryAnalyser: {len(self.students)} students"


class GpaAnalyser(DataAnalyser):

    def __init__(self, students):

        super().__init__(students)

    def analyse(self):

        gpas = []

        for student in self.students:

            gpas.append(float(student["GPA"]))

        high = list(
            filter(lambda x: x > 3.5, gpas)
        )

        self.result = {
            "total_students": len(self.students),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": len(high)
        }

    def print_results(self):

        print("\nGPA ANALYSIS REPORT")

        super().print_results()

    def __str__(self):

        return f"GpaAnalyser: {len(self.students)} students"