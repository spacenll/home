#!/usr/bin/env python3
"""
يولّد نسخًا محسّنة من أعمال المعرض دون المساس بالملفات الأصلية:
  - صور: WebP مصغّرة (للشبكة) + WebP كبيرة (للمعاينة)
  - فيديو: H.264 مضغوط + صورة غلاف WebP
  - assets/data/works.json : مصدر بيانات واحد للصفحة الرئيسية وصفحة المعرض
الاستخدام:  python3 tools/build_media.py
"""
import json, os, subprocess, hashlib
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT_IMG, OUT_VID = "assets/media/img", "assets/media/video"
os.makedirs(OUT_IMG, exist_ok=True); os.makedirs(OUT_VID, exist_ok=True)

# الترتيب والتصنيفات كما في الموقع الأصلي (مع إضافة الفيديوهين الموجودين في المجلد وغير الظاهرين بالرئيسية)
CATS = [
 ("corner","كورنر وبوث","تصميم كورنر وبوث"),
 ("logo","الشعارات","تصميم شعار"),
 ("cups","الأكواب","تصميم أكواب"),
 ("boxes","البوكسات","تصميم بوكسات وعبوات"),
 ("interface","الواجهات والإعلانات","تصميم واجهات وإعلانات"),
 ("cards","الكتيبات والقسائم","تصميم كتيبات وقسائم"),
 ("publications","المنشورات","تصميم منشورات سوشيال ميديا"),
 ("websites","المواقع الإلكترونية","تصميم موقع إلكتروني"),
 ("ads","الفيديوهات","فيديو إعلاني وموشن"),
 ("logo-animation","تحريك الشعار","تحريك شعار"),
]
W = {  # أعمال ذات بيانات خاصة (alt/رابط) موجودة أصلًا في الموقع
 "assets/7/شعار_ثمرة_بن.webp": "شعار وتصميم كوب ثمرة بن",
 "assets/3/1 (1).jpg": "تصميم كوب لقمة كافيه",
 "assets/3/1 (2).jpg": "تصميم كوب جوفا كافيه",
 "assets/3/1 (3).jpg": "تصميم كوب جوفا كافيه",
 "assets/3/1 (4).jpg": "تصميم كوب جوفا كافيه",
 "assets/3/1 (5).jpg": "تصميم كوب كرك البنز",
 "assets/3/1 (7).jpg": "تصميم كوب إيكون كافيه",
 "assets/2/lavacaffee.png": "صفحة روابط لافا كافيه",
 "assets/2/webpage_design (1).jpg": "تصميم موقع شركة مارك تك",
 "assets/2/webpage_design (2).jpg": "تصميم موقع TopMed Clinics الطبي",
 "assets/2/webpage_design (3).jpg": "تصميم متجر SpaceNLL الإلكتروني",
 "assets/2/webpage_design (4).jpg": "تصميم موقع Modern Buildings الإنشائي",
 "assets/2/webpage_design (5).jpg": "تصميم موقع Emaar Gulf Global العقاري",
}
LINKS = {
 "assets/2/lavacaffee.png": "https://lavacoffee1.github.io/branches/",
 "assets/2/webpage_design (1).jpg": "https://marktech-agency.com/",
 "assets/2/webpage_design (2).jpg": "https://topmedclinics.com/",
 "assets/2/webpage_design (3).jpg": "https://spacenll.site/shop",
 "assets/2/webpage_design (4).jpg": "https://modernbuildings.site/",
 "assets/2/webpage_design (5).jpg": "https://emaar-gulf-global.com/",
}
SRC = {  # نفس القوائم الواردة في script.js وgallery.html (اتحاد الاثنين، بلا تكرار)
 "corner": ["assets/6/1 (1).jpeg","assets/6/1 (1).jpg","assets/6/1 (1).png","assets/6/1 (2).jpeg","assets/6/1 (2).jpg","assets/6/1 (3).jpg"],
 "logo": ["assets/7/شعار_ثمرة_بن.webp","assets/7/1 (1).jpg","assets/7/1 (2).jpg","assets/7/1 (1).png","assets/7/1 (2).png","assets/7/1 (3).png"],
 "cups": ["assets/7/شعار_ثمرة_بن.webp","assets/3/1 (1).jpg","assets/3/1 (2).jpg","assets/3/1 (3).jpg","assets/3/1 (4).jpg","assets/3/1 (5).jpg","assets/3/1 (7).jpg"],
 "boxes": ["assets/5/1.png","assets/5/2.png","assets/5/1 (1).jpg","assets/5/1 (2).jpg","assets/5/1 (3).jpg","assets/5/1 (4).jpg","assets/5/1 (5).jpg","assets/5/1 (6).jpg","assets/5/1 (1).jpeg","assets/5/1 (2).jpeg","assets/5/1 (3).jpeg","assets/5/1 (4).jpeg"],
 "interface": ["assets/9/1.jpeg","assets/9/1 (1).jpg","assets/9/1 (2).jpg","assets/9/1 (3).jpg","assets/9/1 (1).png","assets/9/1 (2).png"],
 "cards": ["assets/8/1 (1).jpg","assets/8/1 (2).jpg"],
 "publications": ["assets/10/collage63.jpg","assets/10/1 (1).jpg","assets/10/1 (2).jpg","assets/10/1 (3).jpg","assets/10/1 (4).jpg","assets/10/1 (5).jpg","assets/10/1 (6).jpg","assets/10/1 (7).jpg","assets/10/1 (1).jpeg","assets/10/1 (2).jpeg","assets/10/1 (3).jpeg"],
 "websites": ["assets/2/lavacaffee.png","assets/2/webpage_design (1).jpg","assets/2/webpage_design (2).jpg","assets/2/webpage_design (3).jpg","assets/2/webpage_design (4).jpg","assets/2/webpage_design (5).jpg"],
 "ads": ["assets/4/تصميم دعوات الكترونية بأنواعها.mp4","assets/4/شتاء_نوفا_كوكيزه.mp4","assets/4/videooad.mp4","assets/4/CGI works (1).mp4","assets/4/CGI works (2).mp4","assets/4/motion video (1).mp4","assets/4/motion video (2).mp4"],
 "logo-animation": ["assets/1/logo motion.mp4"],
}
seen = {}   # hash -> record (لتجنّب تكرار نفس الملف في أكثر من تصنيف)
works, stats = [], {"img_in":0,"img_out":0,"vid_in":0,"vid_out":0,"skipped":[]}

def h(p):
    return hashlib.md5(open(p,"rb").read()).hexdigest()[:8]

def do_image(path, cat, idx):
    if not os.path.exists(path):
        stats["skipped"].append(path); return None
    key = h(path)
    if key in seen: return seen[key]
    im = ImageOps.exif_transpose(Image.open(path))
    has_alpha = im.mode in ("RGBA","LA") or (im.mode=="P" and "transparency" in im.info)
    im = im.convert("RGBA" if has_alpha else "RGB")
    base = f"{cat}-{idx:02d}-{key}"
    rec = {}
    for tag, maxw, q in (("t",720,76),("f",1600,82)):
        r = im.copy(); r.thumbnail((maxw, maxw*3), Image.LANCZOS)
        out = f"{OUT_IMG}/{base}-{tag}.webp"
        r.save(out, "WEBP", quality=q, method=6)
        rec[tag] = out; rec[tag+"w"], rec[tag+"h"] = r.size
        stats["img_out"] += os.path.getsize(out)
    stats["img_in"] += os.path.getsize(path)
    seen[key] = rec
    return rec

def do_video(path, cat, idx):
    if not os.path.exists(path):
        stats["skipped"].append(path); return None
    key = h(path)
    if key in seen: return seen[key]
    base = f"{cat}-{idx:02d}-{key}"
    mp4, poster = f"{OUT_VID}/{base}.mp4", f"{OUT_VID}/{base}.webp"
    probe = subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0",path]).decode().strip().split(",")
    w, hh = int(probe[0]), int(probe[1])
    scale = "scale=-2:'min(1280,ih)'" if hh >= w else "scale='min(1280,iw)':-2"
    if not os.path.exists(mp4): subprocess.run(["ffmpeg","-y","-v","error","-i",path,"-vf",scale,"-c:v","libx264","-preset","medium","-crf","28",
                    "-pix_fmt","yuv420p","-movflags","+faststart","-c:a","aac","-b:a","80k","-ac","2",mp4],check=True)
    if not os.path.exists(poster): subprocess.run(["ffmpeg","-y","-v","error","-ss","0.8","-i",path,"-frames:v","1","-vf","scale=720:-2:force_original_aspect_ratio=decrease",
                    "-c:v","libwebp","-quality","78",poster],check=True)
    pw, ph = Image.open(poster).size
    stats["vid_in"] += os.path.getsize(path); stats["vid_out"] += os.path.getsize(mp4)
    rec = {"v": mp4, "p": poster, "pw": pw, "ph": ph}
    seen[key] = rec
    return rec

for cat, label, alt_base in CATS:
    for i, src in enumerate(SRC[cat], 1):
        is_vid = src.endswith(".mp4")
        rec = (do_video if is_vid else do_image)(src, cat, i)
        if not rec: continue
        alt = W.get(src) or f"{alt_base} رقم {i}"
        item = {"cat": cat, "type": "video" if is_vid else "image", "alt": alt}
        if is_vid: item.update(src=rec["v"], poster=rec["p"], w=rec["pw"], h=rec["ph"])
        else: item.update(thumb=rec["t"], full=rec["f"], w=rec["tw"], h=rec["th"], fw=rec["fw"], fh=rec["fh"])
        if src in LINKS: item["link"] = LINKS[src]
        works.append(item)

os.makedirs("assets/data", exist_ok=True)
json.dump({"categories":[{"id":c,"label":l} for c,l,_ in CATS],"works":works},
          open("assets/data/works.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
mb = lambda n: f"{n/1048576:.1f}MB"
print(f"صور:   {mb(stats['img_in'])} → {mb(stats['img_out'])} (نسختان لكل صورة)")
print(f"فيديو: {mb(stats['vid_in'])} → {mb(stats['vid_out'])}")
print(f"عدد الأعمال في works.json: {len(works)}")
if stats["skipped"]: print("مفقود:", stats["skipped"])
