class PlanLayers:
    def __init__(self, sceneModel):
        self.sceneModel = sceneModel

    def __str__(self):
        javascript = f"""
        //Skapa nytt HTML element (panelContainer)
        const parent = document.body;

        //Skapa "collapsible" knapp
        const collapseButton = document.createElement("button");   //expanderar panel
        collapseButton.id = "collapseButton";

        const iconCollapseButton = document.createElement("i");
        iconCollapseButton.className = "fa fa-info";            
        collapseButton.appendChild(iconCollapseButton);

        parent.appendChild(collapseButton);

        const panel = document.createElement("div"); //Infoga div-taggar
        panel.id = "panel";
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

        const collapseButton2 = document.createElement("button");
        collapseButton2.id = "collapseButton2";
        const collapseButton2Icon = document.createElement("i");
        collapseButton2Icon.className = "fa fa-angle-left";
        collapseButton2.appendChild(collapseButton2Icon);  //collapse side
        panelHeader.appendChild(collapseButton2);

        //skapa "subdiv" för innehåll
        const panelContent = document.createElement("div");
        panelContent.id = "panelContent";
        panel.appendChild(panelContent); 

        {self.sceneModel}.on("loaded", create_categories);

        function create_categories() {{
            var i = 0;

            for (const planType in viewer.planTypeCategories) {{ //går igenom nycklarna i JS objektet planTypeCategories (2st)
                //skapa container (div-element) för överkategorier
                const categoryContainer = document.createElement("div");
                categoryContainer.id = "categoryContainer" + (i+1);
                categoryContainer.className = "categoryContainer";

                //skapa rad för överkategorier (pga layout)
                const topCategory = document.createElement("div");
                topCategory.className = "topCategory";

                const topRight = document.createElement("div");
                topRight.className = "topRight";

                //skapa checkboxes
                const checkboxesTop = document.createElement("input");
                checkboxesTop.type = "checkbox";
                checkboxesTop.id = planType;
                checkboxesTop.checked = true;

                topRight.appendChild(checkboxesTop);

                //skapa text för checkbox
                const textTop = document.createElement("span"); //span för att kunna koppla till funktion
                textTop.className = "textTop";
                textTop.textContent = planType;

                //skapa knapp som ska vara collapsible
                const collapseBtnTop = document.createElement("button");
                collapseBtnTop.id = "collapseBtnTop" + (i+1);

                const collapseBtnTopIcon = document.createElement("i");
                collapseBtnTopIcon.className = "fa fa-angle-right";
                collapseBtnTopIcon.id = "collapseBtnTopIcon"+(i+1);
                collapseBtnTop.appendChild(collapseBtnTopIcon);

                const number = i+1; //krävs pga annars får eventlistener nedan fel number
                //detta pga funktionen inte körs förrän man klickar på knappen, under den tiden hinner 
                //variabeln i bli 2 (två loopar körs = 0, 1, vid 2 avslutas loopen), vilket gör att då blir number 2+1=3, och någon sådan bottomContainer har vi ej

                checkboxesTop.addEventListener("click", function() {{
                    toggleVisibilityTop(planType);
                }});

                collapseBtnTop.addEventListener("click", function() {{
                    toggleCategories(number);
                }}); //lägger till eventlistener här då knapp är oåtkomlig utanför funktionen create_categories

                textTop.addEventListener("click", function() {{
                    toggleCategories(number);
                }});

                //lägg till element i div-elementet
                topCategory.appendChild(collapseBtnTop);
                topCategory.appendChild(textTop);

                //lägg till i container
                categoryContainer.appendChild(topCategory);
                categoryContainer.appendChild(topRight);

                //container för underkategorier
                const bottomContainer = document.createElement("div");
                bottomContainer.className = "bottomContainer";
                bottomContainer.id = "bottomContainer" + (i+1);

                var j = 0;

                //gå igenom underkategorier och lägg till 
                for (var category of viewer.planTypeCategories[planType]) {{
                    const bottomCategory = document.createElement("div");
                    bottomCategory.id = "bottomCategory" + (i+1) + "_" + (j+1);
                    bottomCategory.className = "bottomCategory";

                    const checkboxesBottom = document.createElement("input");
                    checkboxesBottom.type = "checkbox";
                    checkboxesBottom.id = category;
                    checkboxesBottom.checked = true; //ifyllda från början

                    const boxID = category;

                    checkboxesBottom.addEventListener("click", function() {{
                        toggleVisibilityBottom(boxID, planType);
                    }});

                    const textBottom = document.createElement("span");
                    textBottom.className = "textBottom";
                    textBottom.textContent = category;
                    textBottom.id = "textBottom" + (i+1) + "_" + (j+1);
                    
                    const count = document.createElement("span");
                    count.className = "count";
                    count.textContent = viewer.planCategories[category].length;
                    
                    const bottomHeader = document.createElement("div");  
                     
                    bottomHeader.className = "bottomHeader";
                    bottomHeader.appendChild(checkboxesBottom);
                    bottomHeader.appendChild(textBottom); 
                
                    bottomCategory.appendChild(bottomHeader);
                    bottomCategory.appendChild(count);
                    
                    if (viewer.planCategories[category].length > 1) {{ //endast om det finns mer än 1 planbestämmelser för kategorin
                        var k = 0;
                        
                        const provisionContainer = document.createElement("div");
                        provisionContainer.className = "provisionContainer";
                        provisionContainer.id = "provisionContainer" + (i+1) + "_" + (j+1);
                        
                        textBottom.classList.add("expandable");
                        
                        const idNbr = (i+1) + "_" + (j+1);
                        
                        textBottom.addEventListener("click", function() {{ //fälla ut och in lista av separata planbestämmelser
                            toggleProvision(idNbr, number);
                        }});
                        
                        for (const provisionID of viewer.planCategories[category]) {{
                            const provisionDiv = document.createElement("div");
                            provisionDiv.className = "provisionDiv";
                            
                            const checkboxesProv = document.createElement("input");
                            checkboxesProv.type = "checkbox";
                            checkboxesProv.id = "checkboxProv" + "_" + provisionID;
                            checkboxesProv.checked = true;
                            
                            const currentPlanType = planType;
                            const currentCategory = category;
                            const provBoxId = checkboxesProv.id;
                            checkboxesProv.addEventListener("click", function() {{
                                toggleVisibilityProvisions(provBoxId, provisionID, currentPlanType, currentCategory);
                            }});
                            
                            const name = viewer.planMetadata[provisionID].name;
                            const shortName = name.slice(0, 25) + "...";
                            const textProv = document.createTextNode(shortName);
                            
                            provisionDiv.appendChild(checkboxesProv);
                            provisionDiv.appendChild(textProv);
                            
                            provisionContainer.appendChild(provisionDiv);
                            
                            k++;  
                        }}
                        bottomCategory.appendChild(provisionContainer);
                    }}
                    
                    bottomContainer.appendChild(bottomCategory);

                    j++;
                }}

                categoryContainer.appendChild(bottomContainer);
                panelContent.appendChild(categoryContainer);

                i++;
            }}
        }}

        collapseButton.addEventListener("click", togglePanelOpen);
        collapseButton2.addEventListener("click", togglePanelClose);

        function togglePanelOpen() {{
            panel.style.width = "340px"; //öppnar den
            collapseButton.style.display = "none"; //döljer knappen 
        }}

        function togglePanelClose() {{
            panel.style.width = "0px"; //stänger den

           setTimeout(function() {{
                collapseButton.style.display = "block";
            }},500);
        }}

        function toggleCategories(number) {{ //fäller in och ut anv- och egensk-bestämmelser
            const content = document.getElementById("bottomContainer"+number);
            const icon = document.getElementById("collapseBtnTopIcon"+number);
            if (content.style.maxHeight) {{ //om öppen ska vi stänga den
                content.style.maxHeight = null;
                icon.className = ("fa fa-angle-right");
            }} else {{
                content.style.maxHeight = content.scrollHeight + "px";
                icon.className ="fa fa-angle-down";
            }}
        }}
        
        function toggleProvision(idNbr, number) {{ //fäller in och ut separata planbestämmelser
            const content = document.getElementById("provisionContainer"+idNbr);
            const bContainer = document.getElementById("bottomContainer" + number);
            
            if (content.style.maxHeight) {{
                content.style.maxHeight = null;
            }} else {{
                content.style.maxHeight = content.scrollHeight + "px";
                bContainer.style.maxHeight = "750px"; //uppdatera så att allting får plats
            }}
        }}

        function toggleVisibilityTop(planType) {{ //sätter av och på element/objekt
            const button = document.getElementById(planType);
            const typeChecked = button.checked;

            for (const category of viewer.planTypeCategories[planType]) {{ //pga array är det for...of
                const checkboxBottom = document.getElementById(category);
                const objIDs = viewer.planCategories[category];
                
                checkboxBottom.checked = typeChecked; //dess status beror på typeChecked status
                viewer.scene.setObjectsVisible(objIDs, typeChecked);
                
                for (const prov of viewer.planCategories[category]) {{
                    const provCheckbox = document.getElementById("checkboxProv" + "_" + prov);
                    if (provCheckbox) {{ //vissa är null så måste ha denna check
                        provCheckbox.checked = typeChecked; //sätts av och på beroende på om egenskaps-/ använd-box är på
                    }}
                }}                
            }}
        }}

        function toggleVisibilityBottom(boxID, planType) {{ //sätter av och på element
            const button = document.getElementById(boxID); //boxID = category
            const topButton = document.getElementById(planType);

            const objIDs = viewer.planCategories[boxID]; //en array som resultat
            
            viewer.scene.setObjectsVisible(objIDs, categoryChecked);
            
            for (const prov of objIDs) {{
                const provCheckbox = document.getElementById("checkboxProv" + "_" + prov);
                const categoryChecked = button.checked;
                if (provCheckbox) {{ //måste kolla eftersom alla inte har en provCheckbox
                    provCheckbox.checked = categoryChecked; //checkboxens status
                }}
            }}

            function check_all(category) {{
                const checkbox = document.getElementById(category);
                return checkbox.checked; //returnerar true eller false
            }}

            const allChecked = viewer.planTypeCategories[planType].every(check_all) //kollar alla checkboxar i arrayen

            topButton.checked = allChecked; //allChecked varierar mellan false och true
        }}
        
        function toggleVisibilityProvisions(provBoxId, provisionID, currentPlanType, currentCategory) {{
            const checkboxProv = document.getElementById(provBoxId);
            const checkboxCategory = document.getElementById(currentCategory);
            const checkboxType = document.getElementById(currentPlanType);
            
            viewer.scene.setObjectsVisible([provisionID], checkboxProv.checked); //ser till att enskilda bestämmelsers synlighet kan sättas av och på
            
            function check_all_provisions(provID) {{ //skickar in varje id från planCategories[currentCategory]
                const checkbox = document.getElementById("checkboxProv" + "_" + provID);
                return checkbox.checked; //kollar om box är icheckad, returnerar true eller false
            }}
            
            function check_all_categories(category) {{ //skickar in varje category från planTypeCategories[currentPlanType), dvs går igenom varje
                const checkbox = document.getElementById(category);
                return checkbox.checked; //returnerar true eller false
            }}
            
            const allChecked_provisions = viewer.planCategories[currentCategory].every(check_all_provisions); //går igenom varje id 
            checkboxCategory.checked = allChecked_provisions; //ser till att kategoricheckbox varierar mellan kryssad/ej kryssad
            //om alla bestämmelser i en kategori är checkade så ska kategoriboxen också vara checkad
            
            const allChecked_categories = viewer.planTypeCategories[currentPlanType].every(check_all_categories);
            checkboxType.checked = allChecked_categories; //om alla kategorier av en viss typ av planbestämmelse (egenskaps/använd) är checkade så ska bestämmelsetypboxen också vara checkad  
        }} 
         
        """

        return javascript

    def get_additional_styles(self):
        return {"""#collapseButton {
             background-color: DodgerBlue;
             position: fixed;
             display: block;
             left: 15px;
             top: 15px;
             height: fit-content;
             width: fit-content;
             z-index: 100;
             padding: 12px 16px; /* Some padding */
             font-size: 18px; /* Set a font size */
             border: none; /* Remove borders */
             border-radius: 8px;
             color: white; /* White text */
             cursor:pointer;
             box-shadow: rgba(0, 0, 0, 0.16) 0px 1px 4px;
            }

            #collapseButton:hover {
                background-color: #1870c9;
                transform: translateY(-2px);
                box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
            }

            #collapseButton2 {
                margin-top: 13px;
            }

            #collapseButton2, #collapseBtnTop1, #collapseBtnTop2 {
               height: fit-content;
               width: fit-content;
               font-size: 20px;
               border: none; /* Remove borders */
               background-color: white;
               cursor: pointer; /* Mouse pointer on hover */
           }

        #panel {
            width: 0px;
            font-family: Arial, sans-serif;
            left: 15px;
            top: 15px;
            position: fixed;
            overflow-x: hidden;
            transition: 0.5s;
            background-color: white;
            box-shadow: rgba(0, 0, 0, 0.16) 0px 1px 4px;
            border-radius: 8px;
            max-height: 580px;
        }

        #panelHeader {
            display: flex;
            margin-bottom: 5px;
            margin-left:16px;
            margin-right:16px;
            flex-direction: row;
            flex-wrap: nowrap;
            justify-content: space-between;
        }

        #panelHeader, #panelContent {
            width: auto;
            min-width: auto;
        }

        #panelContent {   /*Containers kommer efter varandra på kolumn */
            display: flex;
            margin-left: 15px;
            margin-right:15px;
            margin-bottom: 15px;
            flex-direction: column;
            max-height: auto;
        }

        .categoryContainer {
            display: grid; /*för att få element på exakt rätt plats*/
            grid-template-areas:
            "topCategory topRight"
            "bottomContainer bottomContainer";
            grid-template-columns: 1fr auto; /*första kolumnen tar upp 1 fraction av categoryContainer (det som är kvar efter auto), den andra är så bred som dess innehåll*/
            align-items: center;
        }

        input[type="checkbox"], .textTop {
            cursor: pointer;
        }

        .topRight {
            grid-area: topRight;
        }

        .categoryContainer:nth-child(2) { /*the style is only applied for the second child of categoryContainer = egenskapsbestämmelser */
            margin-top: 8px;
        }

        .topCategory {
            grid-area: topCategory;
            font-size: 16px;
            display: flex;
            font-weight: bold;
            gap: 5px;
            flex-direction: row;
            align-items: center;
        }

         .bottomContainer {
            font-size: 14px;
            grid-area: bottomContainer;
            padding-left: 20px;

            display: flex;
            flex-direction: column;
            gap: 5px;
        }

        #bottomContainer1, #bottomContainer2 {
            max-height: 0px;
            overflow: hidden;
	        transition: max-height 0.2s ease-out;
        }

        .bottomCategory {
            display: grid;
            grid-template-areas:
            "bottomHeader count"
            "provisionContainer provisionContainer";
            grid-template-columns: 1fr auto;
            align-items: center;   
        }
        
        .bottomHeader {
            display: flex;
            flex-direction: row;
            align-items: center;
            gap: 5px;
            margin: 5px;
        }

        .count {
            grid-area: count;
           font-style: italic; 
        }
        
        .provisionContainer {
            grid-area: provisionContainer;
            display: flex;
            flex-direction: column;
            height: 80px;
            overflow-y: auto;
            max-height: 0px;
	        transition: max-height 0.2s ease-out;
        }
        
        .provisionDiv {
            font-style: italic; 
            display: flex;
            flex-direction: row;
            align-items: center;
            margin: 5px;
            gap: 5px;
            padding-left: 25px;

        }
        
        .textBottom.expandable {
            cursor: pointer;
            transition: font-size 0.2s;
        }
        
        .textBottom.expandable:hover {
            font-size: 13px;

        }

        #title {
            font-size: 20px;
            margin-top: 17px;
            }
                """}

    def get_additional_imports(self):
        return {"""

    const fontAwesome = document.createElement("link");
    fontAwesome.rel = "stylesheet";
    fontAwesome.href = "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css";
    document.head.appendChild(fontAwesome);

        """}

    def get_xeokit_modules_needed(self):
        return set()