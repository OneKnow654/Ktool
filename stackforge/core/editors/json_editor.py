import json

from .base import BaseEditor


class JsonEditor(BaseEditor):
    def load(self):

        return json.loads(self.read())

    def save(self, data):

        self.write(
            json.dumps(
                data,
                indent=2,
            )
        )
