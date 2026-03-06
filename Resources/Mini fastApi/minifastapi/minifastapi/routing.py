import re

class Route:
    def __init__(self, path, method, handler):
        self.path = path
        self.method = method
        self.handler = handler
        self.param_names = []

        # Convert /users/{id} → regex
        pattern = re.sub(r"{(\w+)}", self._extract_param, path)
        self.regex = re.compile(f"^{pattern}$")

    def _extract_param(self, match):
        name = match.group(1)
        self.param_names.append(name)
        return r"([^/]+)"

    def match(self, path, method):
        if method != self.method:
            return None

        match = self.regex.match(path)
        if not match:
            return None

        values = match.groups()
        return dict(zip(self.param_names, values))