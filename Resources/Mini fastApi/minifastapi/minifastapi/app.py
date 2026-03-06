import json
from .routing import Route

class MiniFastAPI:
    def __init__(self):
        self.routes = []

    def get(self, path):
        return self._add_route(path, "GET")

    def post(self, path):
        return self._add_route(path, "POST")

    def _add_route(self, path, method):
        def decorator(func):
            route = Route(path, method, func)
            self.routes.append(route)
            return func
        return decorator

    def resolve(self, path, method):
        for route in self.routes:
            params = route.match(path, method)
            if params is not None:
                return route.handler, params
        return None, None

    def handle_request(self, method, path, body):
        handler, params = self.resolve(path, method)
        if not handler:
            return 404, {"error": "Not Found"}

        if method == "POST" and body:
            try:
                data = json.loads(body)
            except:
                data = {}
            response = handler(**params, body=data)
        else:
            response = handler(**params)

        return 200, response