class PlanMetadata:
    def __init__(self, sceneModel): #skapar instans av  klassen PlanMetaData
        self.sceneModel = sceneModel

    def __str__(self): #returnerar en string representation av PlanMetaData objektet
        javascript = f""" //f-sträng för att kunna använda python-variabler (sceneModel)
        
        //Skapa JS objekt nedan inuti viewer, viewer = själva visningsmiljön
        viewer.planMetadata = {{}}; //Tomt JS objekt, Information om varje objekt/planbestämmelse, dubbelklammer pga f-sträng
        viewer.planCategories = {{}}; //Planbestämmelser indelade efter kategorier, för att enkelt kunna visa endast vissa kategorier
        viewer.planTypeCategories = {{}}; //Planbestämmelser indelade efter egenskaps- och användningsbestämmelser
        
        {self.sceneModel}.on("loaded", loadPlanMetadata); 
        //sceneModel är 3D modellen av IFC-filen (men inte själva IFC filen, utan en 3D representation av den)
        //self refererar till objektet sceneModel som skapas i konstruktorn, och inte parametern
        //när strängen skickas blir {self.sceneModel} till self.sceneModel

        function loadPlanMetadata() {{
            const metaObjects = viewer.metaScene.metaObjects; //Hämtar alla metaobjects, ett metaobject representerar ett IFC-objekt
            //metaObjects är ett JS object som innehåller flera andra JS objects
            console.log(metaObjects);
            
            for (var objID in metaObjects) {{ //går igenom alla nycklar i JS objektet metaObjects, vilket är ID:t för varje JS objekt inuti metaObjects
                if (objID ===  "0Ke7r2XrDC3wBe3G$5M3yu" || objID == "2DQTzOwZz0QR2OX60Pjzut") {{ //Vill ej ha med
                    continue;
                }}
                const metaObj = metaObjects[objID]; //Hämtar enskilda metaobject baserat på id
                //varje sådant objekt är ett eget JS objekt som har egna keys som vi kan loopa genom

                for (const propSet of metaObj.propertySets) {{ //Hämtar propertysets för varje metaobject, for...of går igenom värdena i en itererbar samling, här en array
                // property set är en samling egenskaper som hör ihop, ett metaobjekt kan ha flera propertysets
                    if (propSet.name !== "Pset_DetaljplanBestammelse") {{ // Om propertyset är skilt från DP-set
                        continue; //gör inget
                    }}

                    var properties = {{}}; //ska innehålla de egenskaper som hämtas från property setet, varje metaobj får sin egen properties-"behållare"
                    // Hämtar utvalda properties nedan
                    for (const prop of propSet.properties) {{
                        if (prop.name == "FeatureTyp" || prop.name == "Kategori" || prop.name == "Underkategori" || prop.name == "Anvandningsform"
                        || prop.name == "VertikalAvgransning" || prop.name == "BestammelseFormulering" || prop.name == "Bestammelsevarde") {{

                            var propertyName = prop.name;

                            if (prop.name == "VertikalAvgransning") {{ //ändrar namn
                                propertyName = "Vertikal avgränsning";
                            }}
                            else if (prop.name == "FeatureTyp") {{
                                propertyName = "Typ av planbestämmelse";
                            }}
                            else if (prop.name == "Anvandningsform") {{
                                propertyName = "Användningsform";
                            }}
                            else if (prop.name == "BestammelseFormulering") {{
                                propertyName = "Bestämmelseformulering";
                            }}
                            else if (prop.name == "Bestammelsevarde") {{
                                propertyName = "Bestämmelsevärde";
                            }}

                            properties[propertyName] = prop.value;
                        }}
                    }}

                    viewer.planMetadata[objID] = {{ // objektets ID som nyckel
                        id: objID,
                        name: metaObj.name,
                        properties: properties
                    }};
                    
                    var typeCategory = properties["Typ av planbestämmelse"]; //Hämtar aktuell metaobjekts typ
                    var category = properties["Kategori"]; //Hämtar aktuell metaobjekts kategori
                    
                    typeCategory = typeCategory.charAt(0).toUpperCase() + typeCategory.slice(1) + "r"; //gör första bokstaven till versal, resten till gemener
                    category = category.charAt(0).toUpperCase() + category.slice(1);
                    
                    if (!viewer.planTypeCategories[typeCategory]) {{
                        viewer.planTypeCategories[typeCategory] = [];
                    }}
                    
                    // Lägg till kategorin om den inte redan finns
                    if (!viewer.planTypeCategories[typeCategory].includes(category)) {{
                        viewer.planTypeCategories[typeCategory].push(category); //innehåller endast själva namnen på underkategorierna
                        //exempelvis höjd på byggnadsverk. enskilda objekt för denna kategori är lagrade i planCategories
                    }}
                    
                    if (!viewer.planCategories[category]) {{ //om vi ej sett kategorin innan
                        viewer.planCategories[category] = []; //skapa ny vektor/behållare
                    }}

                    viewer.planCategories[category].push(objID); //lägg till objektid för det objekt sist i denna kategoris vektor
                    //på så sätt samlar man alla objekt inom samma kategori
                }}
            }}

            console.log("Planmetadata:", viewer.planMetadata); //kolla så det funkar
            console.log("Planbestämmelsetyp:", viewer.planTypeCategories);
            console.log("Plankategorier:", viewer.planCategories); 
            
        }}

        """
        return javascript

    # Dessa metoder behövs eftersom Xeopy anropar dem på varje objekt i content
    def get_additional_styles(self):
        return set()

    def get_additional_imports(self):
        return set()

    def get_xeokit_modules_needed(self):
        return set()

def add_plan_metadata(content, sceneModel):
    content.append(PlanMetadata(sceneModel)) # PlanMetadata(sceneModel) skapar ett nytt PlanMetaData-objekt
                                             # Objektet läggs till i listan content