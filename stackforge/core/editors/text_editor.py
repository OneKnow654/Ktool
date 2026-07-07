from .base import BaseEditor


class TextEditor(BaseEditor):
    def append(self, text):

        content = self.read()

        if text not in content:
            content += "\n" + text

            self.write(content)

    def prepend(self, text):

        content = self.read()

        if text not in content:
            self.write(text + "\n" + content)

    def replace(self, old, new):

        content = self.read()

        self.write(content.replace(old, new))

    def contains(self, text):

        return text in self.read()
