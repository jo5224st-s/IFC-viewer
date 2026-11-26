class PlanLayers:
    def __init__(self, sceneModel):
        self.sceneModel = sceneModel

    def __str__(self):
        javascript = f"""
        //Skapa nytt HTML element (panel)
        const panel = document.createElement("div"); //Infoga div-taggar
        panel.id = "panel";
        const parent = document.body;
        parent.appendChild(panel);
        
        //Skapa "subdiv" för knappar och titel
        const panelHeader = document.createElement("div");
        panelHeader.id = "panelHeader";
        panel.appendChild(panelHeader);
        
        const title = document.createElement("h2");
        title.id = "title";
        const titleContent = document.createTextNode("Planbestämmelser");
        title.appendChild(titleContent);
        panelHeader.appendChild(title);
        
        //Skapa "collapsible" knapp
        const collapseButton = document.createElement("button");
        collapseButton.id = "collapseButton";
        const btnContent = document.createTextNode("+");
        collapseButton.appendChild(btnContent);
        panelHeader.appendChild(collapseButton);
        
        //skapa "subdiv" för innehåll
        const panelContent = document.createElement("div");
        panelContent.id = "panelContent";
        panel.appendChild(panelContent);
        
        //skapa "subdiv" för kategorierna
        const categoryContainer1 = document.createElement("div");
        const categoryContainer2 = document.createElement("div");
        
        categoryContainer1.id = "categoryContainer1";
        categoryContainer2.id = "categoryContainer2";
        
        //Lägg till checkboxes för "överkategorier" 
        const topCategory1 = document.createElement("input");
        const topCategory2 = document.createElement("input");
        
        topCategory1.type = "checkbox";
        topCategory2.type = "checkbox"; 
        
        topCategory1.id = "topCategory1";
        topCategory2.id = "topCategory2";
        
        const checkBoxText1 = document.createTextNode("Användningssbestämmelser");
        const checkBoxText2 = document.createTextNode("Egenskapsbestämmelser");
        
        checkBoxText1.id = "checkBoxText1";
        checkBoxText2.id = "checkBoxText2";     
        
        categoryContainer1.appendChild(topCategory1);
        categoryContainer1.appendChild(checkBoxText1);
        
        categoryContainer2.appendChild(topCategory2);
        categoryContainer2.appendChild(checkBoxText2);
        
        panelContent.appendChild(categoryContainer1);
        panelContent.appendChild(categoryContainer2);          
        
        """
        return javascript

    def get_additional_styles(self):
        return {"""#panel {
                    position: fixed;
                    font-family: Arial, sans-serif;
                    width: 23%;
                    left: 20px;
                    top: 20px;
                    background-color: white;
                    padding: 16px;
                    box-shadow: rgba(0, 0, 0, 0.16) 0px 1px 4px;
                    border-radius: 8px;
                }
                
                #panelHeader {
                    display: flex;
                    flex-direction: row;
                    flex-wrap: nowrap;
                    justify-content: space-between;
                }
                
                #panelContent {   /*Containers kommer efter varandra på kolumn */
                    display: flex;
                    flex-direction: column;
                }
                
                #categoryContainer1,
                #categoryContainer2 {   /*innehåll i containers kommer efter varandra på rad */
                    display: flex;
                    flex-direction: row;
                    align-items: center;
                }
                
                #checkBoxText1, #checkBoxText2 {
                    font-size: 15px;
                    font-weight: bold;
                }
                
                #title {
                    font-size: 20px;
                    }
                """}

    def get_additional_imports(self):
        return {}

    def get_xeokit_modules_needed(self):
        return set()

def add_plan_layers(content, sceneModel):
    content.append(PlanLayers(sceneModel))
