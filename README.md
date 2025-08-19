**Chaos Anima QA Task**

This repository contains a Python automation script for rendering a scene in 3ds Max using Anima and VRay, then comparing the rendered image to a reference image to validate the render result.

**Repository Structure**

chaos-anima-qa-task/

script.py # Main automation script

README.md # This file

(Other project files, renders, logs)

**Requirements**

3ds Max 2026 with Python scripting enabled.

Anima plugin installed for 3ds Max.

VRay renderer installed and available in 3ds Max.

Python libraries: pip install pillow

**How It Works**

Generate a temporary 3ds Max Python script
The script.py creates a temporary Max Python script with commands to:

Import an Anima project and a specific scene.

Set VRay as the renderer.

Render the scene to a PNG file.

Run 3ds Max in batch mode
The script launches 3ds Max using the command-line:
3dsmax.exe -mi -silent -u PythonHost temp_render_script.py

-mi → minimal interactive mode

-silent → no UI

-u PythonHost → run the Python script inside 3ds Max

Output logs are saved to error.log.

Compare the render with a reference image
After rendering, the script compares the newly rendered image (render_test.png) with a reference image (QA-Scene-1.ani.png) using Pillow:

Checks if images are pixel-identical within a tolerance (default = 5).

Prints True if the render matches the reference, False otherwise.

**File Paths**

Variable | Description

render_output_path → Path where the render is saved (render_test.png)

reference_path → Path to the reference image for comparison

max_exe_path → Path to the 3ds Max executable

temp_max_py_path → Temporary Python script generated for 3ds Max

Make sure to adjust these paths according to your local setup or CI environment.

**Running the Script**

**Execute:**
python script.py

3ds Max will launch, render the scene, save the output, and perform the image comparison.

Logs are available at error.log.

The result of the comparison is printed in the console.

**GitHub Actions CI Integration**

You can automate this task to run on every push to the main branch using GitHub Actions. Example workflow:

name: Run 3ds Max Python Script

on:
push:
branches:
- main

jobs:
run-3dsmax:
runs-on: windows-latest

steps:  
  - name: Checkout repository  
    uses: actions/checkout@v3

  - name: Run 3ds Max Python script  
    shell: powershell  
    run: |  
      $maxPath = 'C:\Program Files\Autodesk\3ds Max 2026\3dsmax.exe'  
      $scriptPath = '${{ github.workspace }}\script.py'  
      $logFile = '${{ github.workspace }}\script.log'  
        
      & $maxPath -mi -silent -u PythonHost $scriptPath > $logFile 2>&1
