class AnalysisContext:
    def __init__(self):
        self.current_function = None
        self.loop_depth = 0
        self.after_return = False
        self.reports = {}

    def start_function(self, name):
        self.current_function = name
        self.loop_depth = 0
        self.after_return = False
        self.reports[name] = {
            "complexity": 1,
            "security": [],
            "performance": [],
            "dead_code": []
        }

    def end_function(self):
        self.current_function = None
