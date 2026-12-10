class PlanSelection:
    def __init__(self, sceneModel):
        self.sceneModel = sceneModel

    def __str__(self):
        javascript = f"""
        {self.sceneModel}.on("loaded", getClick);
        
        //skapa osynlig infoPanel
        const infoPanel = document.createElement('div');
        infoPanel.id = "infoPanel";
        
        const infoContent = document.createElement('div');
        infoContent.id = "infoContent";
        
        const headingContainer = document.createElement('div');
        headingContainer.id = "headingContainer";
        
        const infoHeading = document.createElement('h2');
        infoHeading.id = "infoHeading";
        
        const closeBtn = document.createElement('button');
        closeBtn.id = "closeBtn";
        
        const closeBtnIcon = document.createElement('i');
        closeBtnIcon.className = "fa fa-times";
        closeBtn.appendChild(closeBtnIcon);
        
        headingContainer.appendChild(infoHeading);
        headingContainer.appendChild(closeBtn);
        
        const infoSubHeading = document.createElement('h3');
        infoSubHeading.id = "infoSubHeading";
        
        document.body.appendChild(infoPanel);
        
        infoPanel.appendChild(headingContainer);
        infoPanel.appendChild(infoSubHeading);
        infoPanel.appendChild(infoContent);
       
        const nextBtn = document.createElement('button');
        nextBtn.id = "nextBtn";
        
        const nextBtnIcon = document.createElement('i');
        nextBtnIcon.className = "fa fa-arrow-right";
        nextBtn.appendChild(nextBtnIcon);
        
        const prevBtn = document.createElement('button');
        prevBtn.id = "prevBtn";
        
        const prevBtnIcon = document.createElement('i');
        prevBtnIcon.className = "fa fa-arrow-left";
        prevBtn.appendChild(prevBtnIcon);
        
        const countBtn = document.createElement('button');
        countBtn.id = "countBtn";
        
        const btnContainer = document.createElement('div');
        btnContainer.id = "btnContainer";
        btnContainer.appendChild(prevBtn);
        btnContainer.appendChild(countBtn);
        btnContainer.appendChild(nextBtn);
        
        infoPanel.appendChild(btnContainer);
        
        closeBtn.addEventListener("click", function() {{
            infoPanel.style.display = "none";
            viewer.scene.setObjectsHighlighted(clickedObjs, false);
        }});
        
        let currentIndex;
        let clickedObjs;
        
        function getClick() {{
            const input = viewer.scene.input;
            
            input.on("mouseclicked", function(canvasCoords) {{ //sparar informationen i evt
                if (clickedObjs) {{ //om ej undefined (vilket den är från start) eller null
                    viewer.scene.setObjectsHighlighted(clickedObjs, false);
                }}
                
                infoPanel.style.display = "none";
                
                const coordinates = [canvasCoords[0], canvasCoords[1]];
                
                clickedObjs = []; //varje gång man klickar återställs arrayen
                
                currentIndex = 0; //återställs till 0 varje gång man klickar på nytt
                
                for (let i = 0; i < 4; i++) {{ //visar max 3 överlappande objekt
                    const pickResult = viewer.scene.pick({{
                    canvasPos: coordinates,
                    }});
                    
                    if (pickResult == null|| pickResult.entity == null) {{ //om det ex bara finns ett objekt
                            break;
                    }}
                     
                    const objId = pickResult.entity.id;
                    
                    if (objId != "0Ke7r2XrDC3wBe3G$5M3yu") {{
                        clickedObjs.push(objId); //hämtar klickade objektID för att sedan kunna hämta information
                        pickResult.entity.pickable=false;
                            
                        console.log(pickResult.entity);
                        console.log(viewer.planMetadata[objId].properties);
                        
                    }}
                }}
                console.log("Alla träffar:", clickedObjs);
                console.log("Antal träffar:", clickedObjs.length);
                console.log("Unika träffar:", [...new Set(clickedObjs)]);
                
                viewer.scene.setObjectsPickable(clickedObjs, true);
                
                if (clickedObjs.length > 0) {{
                    fillInfoPanel(clickedObjs[currentIndex]); //vilket blir första objektet
                    countBtn.textContent = "1 / " + clickedObjs.length;
                }}
                
            }});
        }}
        
        //fyll infoPanel med informationen från klickade objekt
        function fillInfoPanel(clickedObj) {{
            viewer.scene.setObjectsHighlighted(clickedObjs, false); //tar bort gammal highlight
            viewer.scene.setObjectsHighlighted([clickedObj],true); //highlightar nytt objekt       
        
            let content = '<hr style="width:90%;color:gray">';
            let listBegin = '<ul>';
            let listContent = '';
            let listEnd = '</ul>';
            
            const properties = viewer.planMetadata[clickedObj].properties;            
            infoHeading.textContent = properties["Kategori"].charAt(0).toUpperCase() + properties["Kategori"].slice(1);
            infoSubHeading.textContent = viewer.planMetadata[clickedObj].name;

            for (const prop in properties) {{
                if (prop=="Bestämmelseformulering") {{
                    continue;
                }}
                listContent += '<li>' + '<b>' + prop + ':' + '</b>' + ' ' + properties[prop] + '</li>';
            }}
            
            content += listBegin + listContent + listEnd + '<hr style="width:90%;color:gray">';
            infoContent.innerHTML = content;
            infoPanel.style.display = 'block'; 
        }}
        
        prevBtn.addEventListener("click", function() {{
            decreaseIndex();
        }});
        
        nextBtn.addEventListener("click", function() {{
            increaseIndex();
        }});
        
        function decreaseIndex() {{
            if (clickedObjs.length == 1) {{
                return;
            }}

            currentIndex -= 1;
               
            if (currentIndex < 0) {{ //dvs gått förbi index=0
                currentIndex = clickedObjs.length - 1; //sista objektet
            }}
            
            countBtn.textContent = currentIndex+1 + " / " + clickedObjs.length;
            
            fillInfoPanel(clickedObjs[currentIndex]);
        }}
        
        function increaseIndex() {{
            if (clickedObjs.length == 1) {{
                return;
            }}
            currentIndex += 1; 
            
            if (currentIndex > (clickedObjs.length-1)) {{
                currentIndex = 0;
            }}
            
            countBtn.textContent = currentIndex+1 + " / " + clickedObjs.length;
            fillInfoPanel(clickedObjs[currentIndex]);
        }}
        
        """
        return javascript

    def get_additional_styles(self):
            return {"""
            #infoPanel {
                display: none;
                font-family: Arial, sans-serif;
                right: 15px;
                width: 340px;
                top: 15px;
                position: fixed;
                background-color: white;
                box-shadow: rgba(0, 0, 0, 0.16) 0px 1px 4px;
                border-radius: 8px;
                z-index: 100;
            }
            
            #headingContainer {
                display: flex;
                flex-direction: row;
                justify-content: space-between;
            }
            
            #infoHeading {
                font-size: 20px;
                margin: 15px 15px 10px 15px;
            }
            
            #infoSubHeading {
                font-size: 16px;
                margin: 5px 15px 15px 15px;
            }
            
            #infoContent ul {
               font-size: 14px;
            }
            
            #infoContent li {
                padding: 4px 0;
            }
             
            #btnContainer {
                display: flex;
                flex-direction: row;
                margin-right: 15px;
                margin-left: 15px;
                margin-bottom: 15px;
                margin-top: 35px;
                justify-content: space-between;
            }
            
            #nextBtn, #prevBtn {
                border-radius: 50px;
	            width: 25px;
	            height: 25px;
                color: white;
                background-color: DodgerBlue;
                border: none;
                font-weight: bold;
                cursor: pointer;
                font-size: 16px;
                box-shadow: rgba(0, 0, 0, 0.16) 0px 1px 4px;
            }
            
            #closeBtn {
                margin: 15px 15px 10px 0;
                border-radius: 50px;
                width: 25px;
                font-size: 13px;
                align: center;
                height: 25px;
                border: 1px solid white;
                box-shadow: rgba(0, 0, 0, 0.16) 0px 1px 4px;
                background: #CC3300;
                color: white;
                cursor: pointer;
            }
            
            #nextBtn:hover, #prevBtn:hover {
                 background-color: #1870c9;
            }
            
            #countBtn {
                font-family: Arial, sans-serif;
                background-color: lightgrey;
                border-radius: 8px;
                box-shadow: rgba(0, 0, 0, 0.16) 0px 1px 4px;
                border: none;
                font-size: 12px;
	            padding: 5px 11px;
	            font-weight: bold;    
            }
            """
            }

    def get_additional_imports(self):
            return {}

    def get_xeokit_modules_needed(self):
            return set()

def add_plan_selection(content, sceneModel):
        content.append(PlanSelection(sceneModel))