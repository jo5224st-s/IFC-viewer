class PlanLayers:
    def __init__(self, **kwargs):
        pass

    def __str__(self):
        pass

    def get_additional_styles(self):
        return {}

    def get_additional_imports(self):
        return {}

    def get_xeokit_modules_needed(self):
        return set()

def add_plan_layers(content):
    content.append(PlanLayers())
