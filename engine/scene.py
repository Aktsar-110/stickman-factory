"""Cinematic scene composition, props, backgrounds and camera movement."""
from PIL import Image, ImageDraw, ImageFont
from .character import draw_character
import math, os

def font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf" if bold else "/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf",
    ]
    for f in candidates:
        if os.path.exists(f):
            try: return ImageFont.truetype(f,size)
            except Exception: pass
    return ImageFont.load_default()

def _gradient(size, top, bottom):
    """Create a vertical RGB gradient efficiently (one Pillow draw per scanline)."""
    w, h = size
    im = Image.new("RGB", size)
    draw = ImageDraw.Draw(im)
    denom = max(1, h - 1)
    for y in range(h):
        q = y / denom
        color = tuple(
            int(top[channel] * (1 - q) + bottom[channel] * q)
            for channel in range(3)
        )
        draw.line((0, y, w, y), fill=color)
    return im

def _prop(d, name, cx, cy, scale=1):
    if name=="flag":
        d.line((cx,cy-100*scale,cx,cy+10*scale),fill=(35,35,40),width=max(2,int(5*scale)))
        d.polygon([(cx,cy-98*scale),(cx+65*scale,cy-82*scale),(cx,cy-65*scale)],fill=(185,50,55))
    elif name=="microphone":
        d.line((cx,cy,cx,cy+48*scale),fill=(35,35,40),width=max(2,int(5*scale)))
        d.rounded_rectangle((cx-10*scale,cy-25*scale,cx+10*scale,cy+8*scale),radius=int(8*scale),fill=(65,75,90))
    elif name=="papers":
        for i in range(3):
            d.rectangle((cx-28*scale+i*5,cy-30*scale+i*4,cx+28*scale+i*5,cy+35*scale+i*4),fill=(245,240,220),outline=(70,70,75),width=2)
    elif name=="tank":
        d.rectangle((cx-75*scale,cy-20*scale,cx+75*scale,cy+25*scale),fill=(73,91,73),outline=(30,40,35),width=3)
        d.rectangle((cx-35*scale,cy-40*scale,cx+30*scale,cy-18*scale),fill=(88,105,78),outline=(30,40,35),width=2)
        d.rectangle((cx+10*scale,cy-36*scale,cx+95*scale,cy-29*scale),fill=(45,55,45))
        for x in (cx-48*scale,cx,cx+48*scale):
            d.ellipse((x-15*scale,cy+12*scale,x+15*scale,cy+42*scale),fill=(35,40,35))
    elif name=="newspaper":
        d.rectangle((cx-42*scale,cy-52*scale,cx+42*scale,cy+52*scale),fill=(245,242,224),outline=(45,45,50),width=3)
        d.text((cx-30*scale,cy-40*scale),"NEWS",font=font(int(13*scale),True),fill=(40,40,45))
        for y in (-12,2,16):
            d.line((cx-28*scale,cy+y*scale,cx+28*scale,cy+y*scale),fill=(90,90,90),width=2)
    elif name=="chair":
        d.rectangle((cx-42*scale,cy-55*scale,cx+42*scale,cy-45*scale),fill=(130,75,45))
        d.rectangle((cx-40*scale,cy-100*scale,cx-30*scale,cy-48*scale),fill=(130,75,45))
        d.line((cx-30*scale,cy-45*scale,cx-38*scale,cy+28*scale),fill=(95,55,35),width=max(3,int(8*scale)))
        d.line((cx+30*scale,cy-45*scale,cx+38*scale,cy+28*scale),fill=(95,55,35),width=max(3,int(8*scale)))

def render_frame(project, scene, scene_index, local_t, global_t):
    w,h=project.width,project.height
    palettes={
        "palace":((24,39,66),(75,91,116)),
        "podium":((27,50,77),(107,126,147)),
        "office":((43,44,59),(111,91,83)),
        "street":((30,49,58),(126,102,79)),
        "newsroom":((18,29,43),(66,89,104)),
        "stage":((41,28,55),(119,68,73)),
    }
    top,bottom=palettes.get(scene.visual,palettes["stage"])
    if getattr(scene, "image_path", ""):
        # Still-image mode: fit the supplied image to the canvas and apply a gentle Ken Burns push-in.
        source = Image.open(scene.image_path).convert("RGB")
        sw, sh = source.size
        scale = max(w / sw, h / sh)
        nw, nh = int(sw * scale), int(sh * scale)
        source = source.resize((nw, nh), Image.Resampling.LANCZOS)
        left, top_crop = (nw - w) // 2, (nh - h) // 2
        source = source.crop((left, top_crop, left + w, top_crop + h))
        zoom = 1.0 + 0.045 * min(1.0, max(0.0, local_t / max(0.01, scene.seconds)))
        zw, zh = int(w * zoom), int(h * zoom)
        source = source.resize((zw, zh), Image.Resampling.LANCZOS)
        dx, dy = (zw - w) // 2, (zh - h) // 2
        im = source.crop((dx, dy, dx + w, dy + h)).convert("RGBA")
        # Slight dark overlay keeps titles and captions readable.
        shade = Image.new("RGBA", (w, h), (0, 0, 0, 42))
        im = Image.alpha_composite(im, shade)
        d=ImageDraw.Draw(im,"RGBA")
    else:
        im=_gradient((w,h),top,bottom); d=ImageDraw.Draw(im,"RGBA")
    # Atmospheric spotlights and skyline
    for i in range(5):
        x=int(w*(i+.5)/5)
        d.ellipse((x-w*.13,h*.08,x+w*.13,h*.72),fill=(255,220,160,13))
    ground=int(h*.78)
    if not getattr(scene, "image_path", ""):
        d.rectangle((0,ground,w,h),fill=(18,24,34,255))
    # Background architecture
    if not getattr(scene, "image_path", "") and scene.visual=="palace":
        for x in (w*.18,w*.5,w*.82):
            d.rectangle((x-w*.07,h*.24,x+w*.07,ground),fill=(48,57,77),outline=(170,150,120),width=3)
            d.arc((x-w*.07,h*.15,x+w*.07,h*.38),180,360,fill=(205,180,130),width=5)
        d.polygon([(w*.1,h*.24),(w*.5,h*.08),(w*.9,h*.24)],fill=(80,64,69))
    elif not getattr(scene, "image_path", "") and scene.visual=="podium":
        d.rectangle((w*.08,h*.15,w*.92,h*.22),fill=(135,43,52))
        for i in range(7):
            x=w*(.12+i*.12)
            d.ellipse((x-7,h*.18-7,x+7,h*.18+7),fill=(235,205,125))
    elif not getattr(scene, "image_path", "") and scene.visual=="street":
        for i in range(7):
            x=i*w/7
            bh=h*(.25+(i%3)*.08)
            d.rectangle((x,ground-bh,x+w/10,ground),fill=(39,56,70))
            for yy in range(int(ground-bh+20),ground-20,35):
                d.rectangle((x+10,yy,x+22,yy+13),fill=(210,178,112,100))
    elif not getattr(scene, "image_path", "") and scene.visual=="newsroom":
        d.rectangle((w*.08,h*.12,w*.92,h*.36),fill=(10,19,31),outline=(90,145,165),width=4)
        d.text((w*.13,h*.18),"BREAKING  •  UPDATE",font=font(max(18,int(w*.035)),True),fill=(245,205,95))
    # Stage platform
    if not getattr(scene, "image_path", ""):
        d.rectangle((0,ground,w,h),fill=(21,27,37))
        d.line((0,ground,w,ground),fill=(210,175,105),width=max(2,int(h*.004)))
    # Props on alternate sides
    prop_x=int(w*(.78 if scene_index%2==0 else .22))
    if not getattr(scene, "image_path", ""):
        _prop(d,scene.prop,prop_x,int(h*.55),min(w,h)/1000)
    # Characters
    scale=min(w,h)/760
    center=w*.48
    pose={"look":"think","speech":"speech","argue":"angry","surprise":"surprise","react":"sad","laugh":"laugh"}.get(scene.action,"idle")
    if not getattr(scene, "image_path", ""):
        draw_character(im,int(center),ground,scale=scale*1.05,role="leader",pose=pose,t=global_t,label="LEADER")
        if scene_index in (2,3,4):
            draw_character(im,int(w*.23),ground,scale=scale*.82,role="general",pose="point" if scene_index==3 else "idle",t=global_t*.9,label="GENERAL")
    # Camera push-in simulated by title / framing movement kept subtle
    title=scene.heading
    margin=int(w*.06)
    d.rounded_rectangle((margin,int(h*.055),w-margin,int(h*.15)),radius=18,fill=(8,14,24,175),outline=(238,194,105,180),width=2)
    f=font(max(18,int(w*.038)),True)
    bb=d.textbbox((0,0),title,font=f); tw=bb[2]-bb[0]
    d.text(((w-tw)/2,int(h*.08)),title,font=f,fill=(255,239,205))
    # Captions: high-contrast lower third
    caption=scene.narration
    cf=font(max(18,int(w*.033)))
    box_y=int(h*.84)
    d.rounded_rectangle((margin,box_y,w-margin,int(h*.96)),radius=18,fill=(5,10,18,218),outline=(255,255,255,45),width=2)
    # Wrap by pixel width
    words=caption.split(); lines=[]; line=""
    for word in words:
        trial=(line+" "+word).strip()
        if d.textbbox((0,0),trial,font=cf)[2] <= w-2*margin-35: line=trial
        else:
            if line: lines.append(line)
            line=word
    if line: lines.append(line)
    line_h=int(h*.042); max_lines=3
    lines=lines[:max_lines]
    y=box_y+(int(h*.12)-len(lines)*line_h)//2
    for ln in lines:
        bb=d.textbbox((0,0),ln,font=cf); d.text(((w-(bb[2]-bb[0]))/2,y),ln,font=cf,fill=(255,255,255))
        y+=line_h
    # Progress indicator
    total=len(project.scenes)
    d.rectangle((0,h-8,w,h),fill=(255,255,255,45))
    d.rectangle((0,h-8,int(w*(scene_index+local_t/scene.seconds)/total),h),fill=(232,177,77))
    return im
