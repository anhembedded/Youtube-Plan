import sys, json
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, "/home/user/Youtube-Plan/tools/vidkit")
from tests.integration.project._vk_project_fixture import write_project
root = Path("/tmp/claude-0/s/409974325797/scratchpad/repro/VP-999_repro")
img = Image.new("RGB", (640, 360), (200, 200, 200)); d = ImageDraw.Draw(img)
for x in range(0, 640, 40): d.line([(x,0),(x,360)], fill=(0,0,0))
for y in range(0, 360, 40): d.line([(0,y),(640,y)], fill=(0,0,0))
d.ellipse([280,140,360,220], fill=(220,40,40))  # subject at canvas centre
layer = {"fx":"comic-panel","kind":"inset","picture":"VA-03","polygon":[[0.55,0.1],[0.95,0.1],[0.95,0.5],[0.55,0.5]],
         "enter_seconds":0.5,"enter_offset":[0.2,0.0]}
write_project(root, {"scenes":[{"layers":[layer]}],"pictures":{"VA-01":{"file":"VA-01_va01.png"},"VA-03":{"file":"VA-03_pic.png"}}}, seconds=1, assets={"VA-03":"VA-03_pic.png"})
img.save(root/"VA-03_pic.png")
