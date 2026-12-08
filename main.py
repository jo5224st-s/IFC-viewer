import sys

sys.path.append("/Users/macbookair/PycharmProjects/xeopy")

print(sys.path)

from xeopy import *
import random
from plan_metadata import add_plan_metadata
from plan_layers import add_plan_layers

from plan_symbology import add_plan_symbology
#from plan_selection import add_plan_selection

content = []  # Starting a content for the file

content.append(Viewer())  # Adding Viewer with default settings
content.append(CameraSettings())  # Adding Camera with default settings

# Setting up the IFC setup
content.append(IFCAPIInitiationStart())  # WebIFCLoaderPlugin needs this IFC API initiation start

content.append(WebIFCLoaderPlugin(variable_name="ifcLoader"))  # Creating WebIFCLoaderPlugin required to load IFC
print("Choose IFC file(s) to visualize (separate with comma if multiple files):")
path = input().split(",") # Creates a list of IFC files

for i in range(len(path)): # Runs SceneModelLoading once for each file, adds the possibility to view several files
    content.append(SceneModelLoading(path=path[i], variable_name = "sceneModel" +str(i+1), loader_variable_name="ifcLoader"))

    # Lägg till detaljplanens interaktivitet, olika python filer som adderar JS kod till content
    if path[i] == "models/Detaljplan 2013-01783.ifc" or path[i] == "models/Detaljplan 2013-01783_transparent.ifc": #will only change/modify this file
        add_plan_metadata(content, "sceneModel" + str(i + 1)) #hämtar information från IFC filen ang bestämmelser
        add_plan_layers(content, "sceneModel" + str(i + 1))  # skapa lagerpanel där man kan trycka av och på bestämmelser
        add_plan_symbology(content, "sceneModel" + str(i+1))  # skapar style och färger på olika bestämmelser
        #add_plan_selection(content, "sceneModel" + str(i+1)) #markerar valda bestämmelser + skapar panelen som visar information om objekekt

content.append(End())  # WebIFCLoaderPlugin needs this IFC API initiation to end

# Creating a file
xeokit = Xeokit(content=content, file_path="ifc_viewer2.html")
xeokit.create_and_save()

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    pass


