import sys

sys.path.append("/Users/macbookair/PycharmProjects/xeopy")

print(sys.path)

from xeopy import *
import random
from PlanMetadata import PlanMetadata
from PlanLayers import PlanLayers

from PlanSymbology import PlanSymbology
from PlanSelection import PlanSelection

content = []  # Starting a content for the file

content.append(Viewer())  # Adding Viewer with default settings. Viewer är själva "visningsmiljön" där modellen visas
content.append(CameraSettings(viewer_variable_name = "viewer", eye = [-2.72563808944356, 67.33713124978192, -17.194242832720406],
                              look=[10.956924156821227, 58.933233224312126, -26.700461815817505],
                              up=[0.36985824916236265, 0.8928456429540854, -0.2569660160107901]
))  # Adding Camera with custom settings (fick dem från console.log(viewer.eye) etc)

# Setting up the IFC setup
content.append(IFCAPIInitiationStart())  # WebIFCLoaderPlugin needs this IFC API initiation start

content.append(WebIFCLoaderPlugin(variable_name="ifcLoader"))  # Creating WebIFCLoaderPlugin required to load IFC, skapar IFC loader (verktyg som kan läsa IFC fil) och kopplar till viewern
print("Choose IFC file(s) to visualize (separate with comma if multiple files):")
path = input().split(",") # Creates a list of IFC files

for i in range(len(path)): # Runs SceneModelLoading once for each file, adds the possibility to view several files
    content.append(SceneModelLoading(path=path[i], variable_name = "sceneModel" +str(i+1), loader_variable_name="ifcLoader")) #skapar en enskild 3D modell av IFC-fil, och som placeras i Xeokit scenen (viewer.scene)

    # Lägg till detaljplanens interaktivitet, olika python filer som adderar JS kod till content
    if path[i] == "models/Detaljplan 2013-01783.ifc" or path[i] == "models/Detaljplan 2013-01783_transparent.ifc": #will only change/modify this file
        content.append(PlanMetadata("sceneModel" + str(i + 1))) #hämtar information från IFC filen ang bestämmelser. PlanMetadata(sceneModel) skapar ett nytt PlanMetaData-objekt. Objektet läggs till i listan content
        content.append(PlanLayers("sceneModel" + str(i + 1)))  # skapa lagerpanel där man kan trycka av och på bestämmelser
        content.append(PlanSymbology("sceneModel" + str(i + 1))) # skapar style och färger på olika bestämmelser
        content.append(PlanSelection("sceneModel" + str(i + 1))) #markerar valda bestämmelser + skapar panelen som visar information om objekekt

content.append(End())  # WebIFCLoaderPlugin needs this IFC API initiation to end

# Creating a file
xeokit = Xeokit(content=content, file_path="ifc_viewer2.html")
xeokit.create_and_save()

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    pass


