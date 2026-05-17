import maya.cmds as cmds # type: ignore
import json
import os
import functools

# =============================================================================================================================

"""
                                MOLE (MAYA OPEN LIBRARY EXECUTOR) v0.0.1
                                By: Lilith Alexander Bacchus
                                    (Formerly known as Logan)

                                What does this script do?:
                                This script is meant to look into a chosen file path within maya and select 
                                and run your scripts without the need of endlessly creating shelf buttons.

                                currently this is the first interation and proof of concept of my idea
                                and has a bunch of things I need to tweak for future versions. 
                                Currently I cannot dock the Library into the Maya UI, store multiple file paths,
                                or run complex scripts with definitions. the third issue is the most bothersome 
                                so I need to work on that when I get back to it.
"""

# =============================================================================================================================

Version = 'v0.0.1'

# had to put this fucking thing here cause nobody can give me a clear answer on why I cant use relative file paths
# this block is used to run the populated scripts in the tree lister when they are clicked on 
def run_script(filepath):
    print("Executing: " + filepath)
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            exec(f.read())
    else:
        cmds.error("File not found.")

# this uses a os.walk function to view my chosen file path down its heirarchy so it can be displayed on the tree lister
def populate_tree_lister(tree_lister_name, start_path):
    
    items = []
    for root, dirs, files in os.walk(start_path):
        for file in files:
            if file.endswith('.py'):
                full_path = os.path.join(root, file)

                rel_path = os.path.relpath(full_path, start_path)
                tree_path = rel_path.replace("\\", "/")
        
                    # Store tuple: (path, icon, function)
                    # functools.partial is needed to pass arguments to callback
                items.append((tree_path, "python.png", functools.partial(run_script, full_path)))

        cmds.treeLister(tree_lister_name, e=True, add=items)

cache_file = os.path.join(os.path.expanduser('~'), 'MOL_data.json')

def Path_Cache():
    if os.path.exists(cache_file):
            with open(cache_file, 'r') as file:
                data = json.load(file)
                global Cached_Data
                Cached_Data = data
    else:
        cmds.warning("Unable to load .JSON data file")

Path_Cache()

def write_to_cache(*args):
        data = cmds.textField(TextFieldPath, q=True, text=True)
        cmds.treeLister(TreeList, e=True, clr=True)
        populate_tree_lister(TreeList, data)
        print("File path updated to: " + data)

        try:
            with open(cache_file, 'w') as file:
                json.dump(data, file)
                print(f'Data saved to:\n{cache_file}')
        except Exception as e:
            cmds.warning(f"Failed to save JSON: {e}")


def MOLE_Library_UI():
    
    title = 'MOLE ' + Version
    winWidth = 300
    winHeight = 400
    
    # These two lines of code check if the UI is active and deletes the previous instance of it (prevents duplicates)
    if cmds.window(title, exists = True): # delete existing window
        cmds.deleteUI(title, window=True)

    # This is the window that will contain your UI elements, you can place any extra relevant 
    window = cmds.window(title, title=title, w=winWidth, h=winHeight, sizeable=True)

    # This is where you put your main layout, you can also add extra layouts in between UI if you wanna get fancy
    cmds.columnLayout(adj=True, cal='center', co=['both', 10])

    cmds.separator
    cmds.separator(h=10, st='in')

    sysFilePath = cmds.textField(pht='Specify File Path Here:', it=Cached_Data, cc=write_to_cache)
    global TextFieldPath
    TextFieldPath = sysFilePath

    cmds.separator(h=10, st='in')
    
    fl = cmds.formLayout()

    tl = cmds.treeLister()
    global TreeList
    TreeList = tl

    cmds.formLayout(fl, e=True,
                    af=((tl, 'top', 0),
                        (tl, 'left', 0),
                        (tl, 'bottom', 0),
                        (tl, 'right', 0)))

    # Shows the window in your Maya project
    cmds.showWindow(window)

# consult the Maya help doc for UI elements and their flags at: https://help.autodesk.com/cloudhelp/2024/ENU/Maya-Tech-Docs/Commands/cat_Windows.html

# This needs to be somewhere in your code (preferably the end) so the UI actually runs
MOLE_Library_UI()


'''
                      %%%    %%        
                     %%%%    %%%%      
                    %%%%%   %%%%%%     
        %%%%%      %%%%%%   %%%%%%%    
       %%%%%      %%% %%%   %%%%%%     
       %%%%%     %%%  %%%  %%%%%%      
      %%%%%     %%%%  %%%  %%%%%       
     %%%%%   %%%%%%%%%%%%%%   %%%%     
     %%%%%  %%%%%%%%%%%%%%%%%%%%%%%    
    %%%%%    %%%%     %%% %%%%%%%%%%   
   %%%%%    %%%%      %%% %%%%%%%%%%%  
   %%%%%    %%%%      %%%%%%%%%%%%%%%% 
  %%%%%      %%%%%    %  %%%%%%%%%%%   
 %%%%%%%%%%%%%%%%%      %%%%%%%%%      
 %%%%%%%%%%%%%%%        %%%%%%%        
    %%%%%%%%%           %%%%           
         %             %%                                        
'''