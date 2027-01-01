
import fontforge
f = fontforge.font()
f.encoding = "UnicodeFull"
f.familyname = "MissClarendon"
f.fontname = "MissClarendon-Regular"
f.fullname = "MissClarendon Regular"
f.em = 1000
f.ascent = 800; f.descent = 200
capg = f.createChar(0xE000)
capg.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0042.svg")
CAP_H = capg.boundingBox()[3] - capg.boundingBox()[1]
K = 700.0 / CAP_H
f.removeGlyph(capg)
TOPS = {"CAP": 700, "X": 450, "Q": 700, "BOT": 0, "MID": 300}
sp = f.createChar(32)
sp.width = 260

g = f.createChar(36)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0024.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(39)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0027.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["Q"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(44)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_002c.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["BOT"]


g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(45)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_002d.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["MID"]
g.transform((1,0,0,1,0,top-ih))
g.transform((1,0,0,1,0,top-ih/2))
g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(46)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_002e.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["BOT"]


g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(48)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0030.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(49)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0031.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(51)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0033.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(53)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0035.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(55)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0037.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(66)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0042.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(67)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0043.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(68)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0044.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(70)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0046.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(71)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0047.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(72)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0048.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(75)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_004b.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(77)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_004d.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(78)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_004e.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(79)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_004f.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(80)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0050.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(82)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0052.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(83)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0053.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(84)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0054.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(85)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0055.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(87)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0057.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(89)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0059.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(97)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0061.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(98)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0062.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(99)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0063.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(100)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0064.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(101)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0065.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(102)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0066.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(103)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0067.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(104)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0068.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(105)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0069.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(106)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_006a.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(107)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_006b.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(108)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_006c.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(109)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_006d.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(110)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_006e.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(111)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_006f.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(112)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0070.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(114)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0072.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(115)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0073.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(116)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0074.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["CAP"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(117)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0075.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(118)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0076.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(119)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0077.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(120)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0078.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(121)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_0079.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["X"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(8220)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_201c.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["Q"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

g = f.createChar(8221)
g.importOutlines("/home/nobby/life_mag_font_forge/work/svg/clarendon/g_201d.svg")
bb = g.boundingBox()
g.transform((K, 0, 0, K, -K*bb[0], -K*bb[1]))
ih = (bb[3]-bb[1]) * K
top = TOPS["Q"]
g.transform((1,0,0,1,0,top-ih))

g.width = int((bb[2]-bb[0]) * K) + 90
g.left_side_bearing = 45

f.generate("/home/nobby/life_mag_font_forge/work/clarendon/MissClarendon.otf")
print("wrote /home/nobby/life_mag_font_forge/work/clarendon/MissClarendon.otf")
