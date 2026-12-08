class PlanSelection:
    def __init__(self, sceneModel):
        self.sceneModel = sceneModel

    def __str__(self):
        javascript = f"""
        """
        return javascript

        def get_additional_styles(self):
            return {}

        def get_additional_imports(self):
            return {}

        def get_xeokit_modules_needed(self):
            return set()

def add_plan_selection(content, sceneModel):
        content.append(PlanSelection(sceneModel))