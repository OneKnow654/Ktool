from InquirerPy import inquirer


class InstallerMenu:
    def __init__(self, installers):
        self.installers = installers

    def select(self):

        choices = []
        for installer in self.installers:
            choices.append(
                {
                    "name": (f"{installer.name} ({installer.category})"),
                    "value": installer,
                }
            )

        return inquirer.checkbox(
            message="Select packages:",
            choices=choices,
        ).execute()
