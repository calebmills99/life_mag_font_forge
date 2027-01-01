
import fontforge, os
f = fontforge.font()
f.encoding = "UnicodeFull"
f.familyname = "LIFESlab"
f.fontname = "LIFESlab-Bold"
f.fullname = "LIFESlab-Bold"
f.em = 1000
f.ascent = 800; f.descent = 200

capg = f.createChar(0xE000)
capg.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0053.svg")
CAP_H = capg.boundingBox()[3] - capg.boundingBox()[1]
K = 700.0 / CAP_H
f.removeGlyph(capg)
TOPS = {"CAP": 700, "X": 450, "Q": 700, "BOT": 0, "MID": 300}
sp = f.createChar(32)
sp.width = 260

g = f.createChar(8220)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_201c.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["Q"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(83)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0053.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(104)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0068.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(111)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_006f.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(114)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0072.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(116)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0074.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(121)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0079.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(8221)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_201d.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["Q"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(110)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_006e.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(101)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0065.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(100)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0064.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(115)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0073.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(97)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0061.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(117)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0075.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(103)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0067.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(108)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_006c.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(44)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_002c.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
g.transform((1,0,0,1,0,0))
ih = (bb[3]-bb[1]) * K
top = TOPS["BOT"]


g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(45)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_002d.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["MID"]
g.transform((1,0,0,1,0,top-ih))
g.transform((1,0,0,1,0,top-ih/2))
g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(102)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0066.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(105)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0069.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(107)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_006b.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(120)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0078.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(119)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_0077.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))

ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(46)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/shorty/g_002e.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
g.transform((1,0,0,1,0,0))
ih = (bb[3]-bb[1]) * K
top = TOPS["BOT"]


g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

f.generate("/home/nobby/life_mag_font_forge/work/LIFESlab-Bold.otf")
print("wrote /home/nobby/life_mag_font_forge/work/LIFESlab-Bold.otf")
