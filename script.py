import os
import subprocess
from PIL import Image, ImageChops

# === Paths ===
render_output_path = '/anima-qa/QA-Petar/render_test.png'
reference_path = '/anima-qa/QA-Petar/QA-Scene-1.ani.png'
max_exe_path = '/Program Files/Autodesk/3ds Max 2026/3dsmax.exe'

# === 3dsMax Python script content ===
max_py_content = f"""
from pymxs import runtime as mxs

mxs.execute('setAnimaShowSceneVersionWarning false')
mxs.execute('setAnimaReuseLastMaterialPreset true')

render_output_path = '/anima-qa/QA-Petar/render_test.png'
anima_project_path = '/anima-qa/QA-Petar/QA-Petar.aniproj'
anima_scene = 'QA-Scene-1.ani'

result = mxs.importAnimaProjectAndScenes(anima_project_path, anima_scene)
print(f'Import result: {{result}}')

mxs.renderers.current = mxs.VRay()
mxs.renderWidth = 1920
mxs.renderHeight = 1080
mxs.render(outputFile='/anima-qa/QA-Petar/render_test.png')
print(f'Render saved to: /anima-qa/QA-Petar/render_test.png')
"""

# === temporary Max Python script ===
temp_max_py_path = '/anima-qa/QA-Petar/temp_render_script.py'
with open(temp_max_py_path, "w") as f:
    f.write(max_py_content)

# === 3dsMax with Python script ===
print("Launching 3dsMax for rendering...")
commands = [max_exe_path, "-mi", "-silent", "-u", "PythonHost", temp_max_py_path]
log_file = '/anima-qa/QA-Petar/error.log'
with open(log_file, "w") as f:
    try:
        subprocess.run(commands, stdout=f, stderr=subprocess.STDOUT, check=True)
        print(f"3ds Max script executed successfully. Logs saved to {log_file}")
    except subprocess.CalledProcessError as e:
        print(f"Error executing 3ds Max script. Check logs at {log_file}")

# === Image comparison ===
def images_are_equal(img1_path, img2_path, tolerance=5):
    img1 = Image.open(img1_path).convert("RGB")
    img2 = Image.open(img2_path).convert("RGB")
    diff = ImageChops.difference(img1, img2)
    bbox = diff.getbbox()
    if not bbox:
        return True
    extrema = diff.getextrema()
    max_diff = max([ex[1] for ex in extrema])
    return max_diff <= tolerance

if os.path.exists(render_output_path) and os.path.exists(reference_path):
    comparison = images_are_equal(render_output_path, reference_path)
    print(f"Render comparison with reference: {comparison}")
else:
    print("Render or reference image not found.")
