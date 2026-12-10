class PlanSymbology:
    def __init__(self, sceneModel):
        self.sceneModel = sceneModel

    def __str__(self):
        javascript = f"""
        const colors = {{"Bostäder" : [1, 1, 0], //gul
        "Centrum" : [0.647, 0.165, 0.165], //brun
        "Parkering" : [0.8275, 0.8275, 0.8275], //grå
        "Stängsel, utfart och annan utgång" : [0.85, 0.35, 0.30], //röd
        "Begränsning av markens utnyttjande" : [0.90, 0.55, 0.20], //orange
        "Höjd på byggnadsverk" : [0.45, 0.55, 0.75], //blå
        "Ändrad lovplikt" : [0.65, 0.50, 0.70], //lila
        "Utnyttjandegrad" : [0.94, 0.38, 0.57], //rosa
       "Utformning" : [0.00, 0.65, 0.65], //turkos
        "Markreservat för gemensamhetsanläggningar" : [0.75, 0.15, 0.35], //vinröd
        "Skydd mot störningar" : [0.6, 0, 0.75], //mörklila
        "Markens anordnande och vegetation" : [0.55, 0.75, 0.45], //grön
        "Byggnaders användning" : [0.25, 0.75, 0.85]}}; //ljusblå
        
        {self.sceneModel}.on("loaded", createSymbology);
        
        function createSymbology() {{
            //gå igenom alla objekt/id
            for (const category in viewer.planCategories) {{
                const color = colors[category]; //färg efter kategori
                
                const objIDs = viewer.planCategories[category];
                
                for (let id of objIDs) {{
                    const metaObj = viewer.planMetadata[id];
                    
                    if (metaObj) {{ //om metaobj finns
                        viewer.scene.setObjectsColorized([id], color);
                        viewer.scene.setObjectsOpacity([id], 0.6);
                    }}
                }} 
            }}
            
        }}
        """
        return javascript

    def get_additional_styles(self):
        return {}

    def get_additional_imports(self):
        return {}

    def get_xeokit_modules_needed(self):
        return set()

def add_plan_symbology(content, sceneModel):
    content.append(PlanSymbology(sceneModel))
