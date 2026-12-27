#!/usr/bin/env python3
"""شورت 3.  التشغيل: python short.py   (أو أرقام مشاهد لرسمها فقط: python short.py 1 2)"""
import asyncio, math, random, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops

ROOT = Path(__file__).parent
IMG, OUT = ROOT/"images", ROOT/"rendered"
OUT.mkdir(exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
SW, SH = 756, 1344
VOICE, RATE = "ar-SA-HamedNeural", "+12%"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
font = lambda size: ImageFont.truetype(FONT, size)

# cam: (نسبة الوقت، التقريب، x، y)
SCENES = [
 dict(img="01", dur=3, cap=.78, text="54 سنة من حكم العائلة... انمسحت في 11 يوماً!",
      cam=[(0,1.45,.3,.42),(.3,1.3,.34,.45),(.42,1.0,.5,.5),(1,1.1,.45,.5)], shake=[(0,14,3)], fx="alarm",
      sfx=[(0,"siren"),(.05,"boom")], bed="pulse"),
 dict(img="02", dur=6, cap=.79, text="بطلنا طبيب عيون، ورث الكرسي عام 2000، ووعد بالإصلاح. والإصلاح... ما زال يبحث عن العنوان!",
      cam=[(0,1.0,.5,.5),(.3,1.3,.4,.3),(.52,1.3,.45,.32),(.66,1.45,.7,.8),(1,1.55,.72,.82)],
      over=[(1.2,3.6,"نظرك 6/6 يا دكتور",.075,"label")], sfx=[(1.2,"pop"),(4,"pop")], bed="pulse",
      sprite="question"),
 dict(img="03", dur=9, cap=.80, text="في 2011 قال السوريون: حرية. فأجابهم بالحديد والنار. مئات الآلاف قُتلوا، وملايين تشردوا.",
      cam=[(0,1.0,.5,.4),(.36,1.06,.5,.3),(.5,1.06,.5,.6),(1,1.06,.5,.7)], fx="dip", sfx=[], bed="none"),
 dict(img="04", dur=7, cap=.82, text="وبقي جالساً. كيف؟ رِجل من الكرسي تمسكها روسيا، ورِجل تمسكها إيران، وهو يقول: أنا صامد!",
      cam=[(0,1.05,.5,.5),(.28,1.5,.2,.5),(.5,1.5,.78,.5),(.68,1.45,.5,.33),(1,1.15,.5,.45)], wobble=1.8,
      over=[(4.4,5.6,"صمود*",.11,"yellow"),(5.6,7.5,"*البطاريات غير مشمولة",.11,"label")],
      sfx=[(4.4,"pop"),(5.6,"pop")], bed="pulse"),
 dict(img="05", dur=6, cap=.80, text="ثم جاء تشرين الثاني 2024... اتصل بالأصدقاء: الرقم المطلوب مشغول!",
      cam=[(0,1.0,.5,.5),(.32,1.15,.5,.5),(.48,1.65,.2,.48),(.66,1.65,.8,.55),(.8,1.25,.5,.5),(1,1.3,.5,.45)],
      over=[(4.2,6.5,"حاول لاحقاً",.07,"red")], sfx=[(.3,"ring"),(3.9,"busy")], bed="pulse"),
 dict(img="06", dur=10, cap=.85, text="اليوم الثالث: حلب سقطت! اليوم التاسع: حماة! اليوم الحادي عشر: حمص... والباب يدق في دمشق!",
      cam=[(0,1.0,.5,.5),(.7,1.06,.5,.5),(.85,1.25,.3,.55),(1,1.35,.28,.55)],
      shake=[(1,16,.5),(3.6,18,.5),(6,22,.6),(8.3,16,.3),(8.8,18,.3),(9.3,20,.4)], heart=True,
      sfx=[(1,"boom"),(3.6,"boom"),(6,"boom"),(8.3,"knock"),(8.8,"knock"),(9.3,"knock")], bed="heart"),
 dict(img="07-bg", dur=6, cap=.79, text="والقائد الصامد؟ طار إلى موسكو، دون أن يخبر حتى كثيراً من رجاله!",
      cam=[(0,1.0,.5,.5),(.3,1.08,.45,.45),(.55,1.9,.78,.53),(.8,1.9,.8,.525),(1,1.0,.5,.5)],
      sprite="plane", sfx=[(2.6,"plane")], bed="cricket"),
 dict(img="08", dur=5, cap=.80, text="وفُتحت أبواب سجن صيدنايا، وخرج من انتظروا النور سنوات.",
      cam=[(0,1.0,.5,.5),(1,1.18,.5,.57)], fx="glow", sfx=[(.5,"clank")], bed="pad"),
 dict(img="09-bg", dur=7, cap=.055, text="وفي 2026 حكمت عليه محكمة في دمشق بالإعدام غيابياً. طبيب عيون... ولم يرها قادمة!",
      cam=[(0,1.25,.5,.2),(.2,1.25,.5,.2),(.35,1.0,.5,.5),(.8,1.0,.5,.5),(1,1.3,.5,.7)],
      sprite="gavel", shake=[(1.0,20,.4)], sfx=[(1.0,"gavel"),(5.8,"siren")], bed="pulse"),
]

# ---------- الصوت ----------
def secs(d): return np.arange(int(d*SR))/SR
def noise(d, k, seed=1):
    x = np.random.default_rng(seed).uniform(-1, 1, int(d*SR))
    return np.convolve(x, np.ones(k)/k, "same")
def tone(f, d): return np.sin(2*np.pi*f*secs(d))
def thump(f=65, d=.5):
    t = secs(d); return np.sin(2*np.pi*(f*t - f*.4*t*t/d))*np.exp(-t*9)

def sound(name):
    if name == "siren":
        t = secs(1.6); return .22*np.sin(2*np.pi*(750*t - 40*np.cos(2*np.pi*2*t)/1))*np.minimum(1, (1.6-t)*3)
    if name == "pop":
        t = secs(.12); return .5*np.sin(2*np.pi*(450*t + 2200*t*t))*np.exp(-t*30)
    if name == "boom": return .9*thump(70, .9) + .25*noise(.9, 40)*np.exp(-secs(.9)*8)
    if name == "knock": return .8*thump(160, .25) + .5*noise(.25, 8)*np.exp(-secs(.25)*40)
    if name == "gavel": return thump(190, .5) + noise(.5, 3)*np.exp(-secs(.5)*30)
    if name == "whoosh": return .9*noise(.45, 25, 3)*np.sin(np.pi*secs(.45)/.45)**2
    if name == "ring":
        t = secs(1.4); return .12*(np.sin(2*np.pi*880*t)+np.sin(2*np.pi*1100*t))*(np.sin(2*np.pi*14*t) > 0)*((t % .8) < .5)
    if name == "busy":
        t = secs(1.9); return .25*np.sin(2*np.pi*425*t)*((t % .5) < .28)
    if name == "plane":
        return 1.6*noise(2.8, 60, 5)*np.sin(np.pi*secs(2.8)/2.8)**2
    if name == "clank":
        t = secs(1.8); return .18*sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f, k in [(212,3),(557,4),(933,5),(1410,7)])

def bed(kind, d):
    t = secs(d); y = np.zeros_like(t)
    def put(at, s, g):
        i = int(at*SR); n = min(len(s), len(y)-i)
        if n > 0: y[i:i+n] += g*s[:n]
    if kind == "pulse":
        for i in range(int(d/.25)):
            f = [55, 55, 65.4, 55, 73.4, 55, 65.4, 49][(i//2) % 8]
            put(i*.25, (tone(f*2, .22)+.4*tone(f*4, .22))*np.exp(-secs(.22)*11), .5)
            put(i*.25, noise(.04, 2, i)*np.exp(-secs(.04)*90), .12 if i % 2 else .05)
        y += .08*tone(55, d)
    elif kind == "heart":
        at, gap = 0.2, .85
        while at < d:
            put(at, thump(60, .3), .9); put(at+.18, thump(52, .3), .6)
            at += gap; gap = max(.38, gap*.93)
        y += .12*tone(48, d)*np.linspace(.3, 1, len(t))
    elif kind == "cricket":
        for i in range(int(d/.75)):
            for j in range(4):
                put(.3+i*.75+j*.055, tone(4300, .035)*np.hanning(int(.035*SR)), .12)
    elif kind == "pad":
        fade = np.clip((t-.8)/2, 0, 1)*np.clip((d-t)/.8, 0, 1)
        y += fade*sum(.07*tone(f, d) for f in (130.8, 196, 261.6, 329.6, 392))
    return y

def voice(i, text):
    """تسجيلك audio/NN.mp3 أولاً، ثم edge-tts إن توفر."""
    path = ROOT/"audio"/f"{i:02d}.mp3"
    if not path.exists():
        path = OUT/f"tts{i:02d}.mp3"
        try:
            import edge_tts
            asyncio.run(edge_tts.Communicate(text, VOICE, rate=RATE).save(str(path)))
        except Exception as e:
            print(f"المشهد {i}: بلا تعليق صوتي ({e})"); return None
    raw = subprocess.check_output(["ffmpeg","-v","error","-i",str(path),"-f","f32le","-ac","1","-ar",str(SR),"-"])
    return np.frombuffer(raw, np.float32)

# ---------- النصوص ----------
def chunks(text):
    group = []
    for word in text.split():
        group.append(word)
        if len(group) == 4 or word[-1] in ".!؟:" or word.endswith("..."):
            yield group; group = []
    if group: yield group

def caption(words, active):
    f = font(70); space = f.getlength(" ")
    lines, line, width = [], [], 0
    for i, w in enumerate(words):
        ww = f.getlength(w, direction="rtl")
        if line and width+space+ww > 940:
            lines.append((line, width)); line, width = [], 0
        width += ww + (space if line else 0); line.append((i, w, ww))
    lines.append((line, width))
    im = Image.new("RGBA", (W, 110*len(lines)+30)); d = ImageDraw.Draw(im)
    for n, (line, width) in enumerate(lines):
        right = (W+width)/2
        for i, w, ww in line:
            d.text((right-ww, 15+n*110), w, font=f, direction="rtl",
                   fill=(255,214,10) if i == active else "white", stroke_width=9, stroke_fill="black")
            right -= ww+space
    return im

def label(text, style):
    f = font(74)
    box = f.getbbox(text, direction="rtl")
    w, h = box[2]-box[0]+80, box[3]-box[1]+70
    bg, fg = {"label": ("white", "black"), "yellow": ((255,214,10), "black"), "red": ((205,30,35), "white")}[style]
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,w-1,h-1), 28, fill=bg, outline="black", width=7)
    d.text((40-box[0], 35-box[1]), text, font=f, fill=fg, direction="rtl")
    return im

def place(frame, im, cy, scale=1.0):
    if scale != 1: im = im.resize((max(1, int(im.width*scale)), max(1, int(im.height*scale))))
    frame.paste(im, ((W-im.width)//2, int(cy*H-im.height/2)), im)

def pop(t):
    p = min(1, t/.25); return 1 + 2.7*(p-1)**3 + 1.7*(p-1)**2 if p > 0 else .01

# ---------- الصورة ----------
def load(s):
    name = IMG/f"{s['img']}.png"
    return Image.open(name if name.exists() else IMG/f"{s['img']}.jpeg").convert("RGB")

def animate(src, sprite, kind, t, dur):
    if not kind: return src
    im = src.copy(); p = t/dur
    if kind == "question":                               # حيرة السلحفاة
        d = ImageDraw.Draw(im)
        for k, (x, y) in enumerate([(455, 1030), (425, 975), (470, 930)]):
            if t > 3.8 + k*.35:
                d.text((x, y + 6*math.sin(t*6+k)), "؟", font=font(44+10*k), anchor="mm",
                       fill=(215,30,35), stroke_width=4, stroke_fill="white")
    elif kind == "plane":
        q = min(1, max(0, (p-.25)/.7)); k = 1.12 - .5*q
        part = sprite.resize((int(sprite.width*k), int(sprite.height*k)), Image.BICUBIC)
        cx, cy = 600 + 50*q, 638 - 30*q
        im.paste(part, (int(cx-part.width/2), int(cy-part.height/2)), part)
    elif kind == "gavel":
        # ضربة عند الثانية 1.0
        if t < .75: a = -30*min(1, t/.6)
        elif t < 1.0: a = -30 + 46*((t-.75)/.25)**2
        else: a = 16*math.exp(-(t-1)*5)
        layer = Image.new("RGBA", src.size); b = sprite.info["box"]
        layer.paste(sprite, b)
        layer = layer.rotate(a, Image.BICUBIC, center=(437, 226))
        im.paste(layer, (0, 0), layer)
    return im

def keyframe(keys, p):
    for a, b in zip(keys, keys[1:]):
        if p <= b[0]:
            e = (p-a[0])/(b[0]-a[0]); e = e*e*(3-2*e)
            return [a[i]+(b[i]-a[i])*e for i in (1,2,3)]
    return list(keys[-1][1:])

def camera(im, z, cx, cy, roll):
    k = W/SW*z
    c, s = math.cos(roll), math.sin(roll)
    hw = (abs(c)*W + abs(s)*H)/2/k; hh = (abs(s)*W + abs(c)*H)/2/k
    x = min(max(cx*SW, hw), SW-hw); y = min(max(cy*SH, hh), SH-hh)
    a, b, d, e = c/k, -s/k, s/k, c/k
    return im.transform((W,H), Image.AFFINE, (a, b, x-a*W/2-b*H/2, d, e, y-d*W/2-e*H/2), Image.BICUBIC)

def radial(cx, cy, r):
    yy, xx = np.mgrid[0:H, 0:W]
    m = np.clip(1-np.hypot(xx-cx*W, yy-cy*H)/(r*W), 0, 1)**2
    return Image.fromarray((m*255).astype(np.uint8))

def render(i, frames):
    s = SCENES[i-1]; dur = frames/FPS
    src = load(s); sprite = None
    if s.get("sprite") not in (None, "question"):
        sprite = Image.open(IMG/f"{s['sprite']}.png").convert("RGBA")
        if s["sprite"] == "gavel": sprite.info["box"] = GAVEL_AT
    glow = radial(.5, .57, .75) if s.get("fx") == "glow" else None
    groups = list(chunks(s["text"]))
    total = sum(len(w)+2 for g in groups for w in g)
    spoken = min(dur-.15, s.get("spoken") or dur-.4)
    timeline, at = [], .05
    for g in groups:
        for n, w in enumerate(g):
            end = at + spoken*(len(w)+2)/total; timeline.append((at, end, g, n)); at = end
    cache, labels = {}, {}
    enc = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),
        "-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p",str(OUT/f"part{i:02d}.mp4")], stdin=subprocess.PIPE)
    rng = random.Random(i)
    motes = [(rng.random()*W, rng.random()*H, rng.uniform(2,5)) for _ in range(60)]
    for n in range(frames):
        t = n/FPS
        z, cx, cy = keyframe(s["cam"], n/frames)
        if i not in (1, 3, 8): z *= 1 + .09*max(0, 1-t/.3)**2      # دخول قوي للمشهد
        if s.get("heart"): z *= 1 + .025*max(0, math.sin(t*(6+t*.5)))**6
        for at_, force, length in s.get("shake", []):
            if at_ <= t < at_+length:
                f = force*(1 - .6*(t-at_)/length)/SW
                cx += f*math.sin(t*71); cy += f*.6*math.sin(t*89); z = max(z, 1.05)
        roll = 0
        if s.get("wobble"):
            roll = math.radians(s["wobble"])*math.sin(t*5); z = max(z, 1.09)
        frame = camera(animate(src, sprite, s.get("sprite"), t, dur), z, cx, cy, roll)

        fx = s.get("fx")
        if fx == "alarm":
            frame = Image.blend(frame, Image.new("RGB", frame.size, (220,0,0)), .16*max(0, math.sin(t*12)))
        elif fx == "dip":
            dark = max(0, 1-abs(n/frames-.43)/.08)
            frame = Image.blend(frame, Image.new("RGB", frame.size), min(1, dark*1.4))
        elif fx == "glow":
            strength = .22 + .1*math.sin(t*2.2)
            frame.paste((255,236,190), (0,0), glow.point(lambda v: int(v*strength)))
            d = ImageDraw.Draw(frame, "RGBA")
            for x, y, r in motes:
                y2 = (y - t*45) % H; x2 = x + 25*math.sin(t+y)
                d.ellipse((x2-r, y2-r, x2+r, y2+r), fill=(255,240,200,110))

        if i == 1:                                                   # العدّاد
            number = str(min(11, 1+int(t/.09)))
            beat = 1 + .1*max(0, math.sin(t*12)) if number == "11" else 1
            c = Image.new("RGBA", (520, 400)); d = ImageDraw.Draw(c)
            d.text((260, 200), number, font=font(300), anchor="mm", fill=(230,25,30), stroke_width=18, stroke_fill="white")
            place(frame, c, .15, beat)
        for a, b, text, y, style in s.get("over", []):
            if a <= t < b:
                im = labels.setdefault(text, label(text, style))
                place(frame, im, y, pop(t-a))
        for a, b, g, k in timeline:
            if a <= t < b:
                key = (tuple(g), k)
                if key not in cache: cache[key] = caption(g, k)
                place(frame, cache[key], s["cap"])
                break
        if fx != "dip" and i != 8 and i > 1 and n < 4:              # ومضة انتقال
            frame = Image.blend(frame, Image.new("RGB", frame.size, "white"), .55*(1-n/4))
        if (i in (3, 8) and n < 12):
            frame = Image.blend(Image.new("RGB", frame.size), frame, n/12)
        if i == 9 and 30 <= n < 34:
            frame = Image.blend(frame, Image.new("RGB", frame.size, "white"), .5)
        enc.stdin.write(frame.tobytes())
    enc.stdin.close()
    assert enc.wait() == 0

def main():
    voices = [voice(i, s["text"]) for i, s in enumerate(SCENES, 1)]
    frames = []
    for s, v in zip(SCENES, voices):
        spoken = len(v)/SR if v is not None else None
        s["spoken"] = spoken
        frames.append(round(max(s["dur"], (spoken or 0)+.35)*FPS))
    wanted = [int(a) for a in sys.argv[1:]]
    for i in wanted or range(1, len(SCENES)+1):
        render(i, frames[i-1]); print("رُسم المشهد", i, flush=True)
    if wanted: return

    total = sum(frames)/FPS
    mix = np.zeros(int(total*SR)+SR)
    def put(at, sig, gain=1.0):
        a = int(at*SR); n = min(len(sig), len(mix)-a)
        mix[a:a+n] += gain*sig[:n]
    start = 0
    has_voice = any(v is not None for v in voices)
    for i, (s, n, v) in enumerate(zip(SCENES, frames, voices), 1):
        d = n/FPS
        put(start, bed(s["bed"], d), .35 if has_voice else .6)
        if i not in (1, 3, 8): put(max(0, start-.2), sound("whoosh"), .5)
        for at, name in s["sfx"]: put(start+at, sound(name), .55 if has_voice else .8)
        if v is not None: put(start+.05, v.astype(np.float64), 1.0)
        start += d
    mix = mix[:int(total*SR)]
    mix *= .92/max(.01, np.abs(mix).max())
    with wave.open(str(OUT/"mix.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix*32767).astype(np.int16).tobytes())
    (OUT/"list.txt").write_text("".join(f"file 'part{i:02d}.mp4'\n" for i in range(1, len(SCENES)+1)))
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(OUT/"list.txt"),"-i",str(OUT/"mix.wav"),
        "-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart","-shortest",str(OUT/"short3.mp4")], check=True)
    print(f"تم: rendered/short3.mp4  ({total:.1f} ث)")

GAVEL_AT = (396, 188)
if __name__ == "__main__":
    main()
