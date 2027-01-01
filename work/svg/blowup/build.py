
import fontforge, os
f = fontforge.font()
f.encoding = "UnicodeFull"
f.familyname = "LIFESlab"
f.fontname = "LIFESlab-Text"
f.fullname = "LIFESlab-Text"
f.em = 1000
f.ascent = 800; f.descent = 200

capg = f.createChar(0xE000)
capg.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0054.svg")
CAP_H = capg.boundingBox()[3] - capg.boundingBox()[1]
K = 700.0 / CAP_H
f.removeGlyph(capg)
TOPS = {"CAP": 700, "X": 450, "Q": 700, "BOT": 0, "MID": 300}
sp = f.createChar(32)
sp.width = 260

g = f.createChar(84)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0054.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(104)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0068.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(101)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0065.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(83)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0053.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(99)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0063.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(110)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_006e.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(115)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0073.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(97)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0061.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(116)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0074.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(76)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_004c.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(111)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_006f.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(39)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0027.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["Q"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(66)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0042.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(108)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_006c.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(119)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0077.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(45)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_002d.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["MID"]
g.transform((1,0,0,1,0,top-ih))
g.transform((1,0,0,1,0,top-ih/2))
g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(85)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0055.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(80)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_0050.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(44)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/blowup/g_002c.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
g.transform((1,0,0,1,0,0))
ih = (bb[3]-bb[1]) * K
top = TOPS["BOT"]


g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

f.generate("/home/nobby/life_mag_font_forge/work/LIFESlab-Text.otf")
print("wrote /home/nobby/life_mag_font_forge/work/LIFESlab-Text.otf")
