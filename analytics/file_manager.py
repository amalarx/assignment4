import os


class FileManager:

    def __init__(self, filename, output_folder="output"):
        self.filename = filename
        self.output_folder = output_folder

    def check_file(self):
        print("Checking file...")

        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True

        raise FileNotFoundError(
            f"File not found: {self.filename}"
        )

    def create_output_folder(self):
        print("Checking output folder...")

        if not os.path.exists(self.output_folder):
            os.makedirs(self.output_folder)

            print(
                f"Output folder created: {self.output_folder}"
            )

        else:
            print(
                f"Output folder already exists: {self.output_folder}"
            )