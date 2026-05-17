import maya.cmds as cmds # type: ignore
import maya.mel as mel # type: ignore

# 1. Get the name of the current active shelf
top_shelf = mel.eval('$temp = $gShelfTopLevel')
current_shelf = cmds.tabLayout(top_shelf, query=True, selectTab=True)

InstallCommand = "import MOLE_Core\nMOLE_Core.MOLE_Library_UI()"

# 2. Create the shelf button
cmds.shelfButton(
    parent=current_shelf,
    label='MOLE',
    command=InstallCommand,
    image='commandButton.png',  # Use a default Maya icon or path to a .png
    annotation='Tool Library',
    sourceType='python')