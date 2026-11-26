class PlanLayers:
    def __init__(self, sceneModel):
        self.sceneModel = sceneModel

    def __str__(self):
        javascript = f"""
        //Skapa HTML element (panel)
        const panel = document.createElement("div"); //Infoga div-taggar
        panel.id = "catPanel";
        const panelContent = document.createTextNode("Planbestämmelser");
        panel.appendChild(panelContent);
        const parent = document.body;
        parent.appendChild(panel);
        
        """
        return javascript

    def get_additional_styles(self):
        return {"""#catPanel {
                    position: fixed;
                    font-family: Verdana, sans-serif;
	                font-size: 15px;
	                font-weight: bold;
                    left: 20px;
                    top: 20px;
                    background-color: white;
                    padding: 16px;
                    box-shadow: rgba(0, 0, 0, 0.16) 0px 1px 4px;
                    border-radius: 8px;
                }"""}

    def get_additional_imports(self):
        return {}

    def get_xeokit_modules_needed(self):
        return set()

def add_plan_layers(content, sceneModel):
    content.append(PlanLayers(sceneModel))
