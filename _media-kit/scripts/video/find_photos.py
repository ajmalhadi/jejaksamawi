"""Find and register public-domain photos for story videos (The Met Open Access, CC0).

Search (prints candidates; only public-domain objects with an image):
    python3 find_photos.py search "Frith Jerusalem" "Nile" "Qur'an folio"
Download one and add it to assets/photos/photos.json under a short key:
    python3 find_photos.py add <key> <met_object_id> "<BM credit line>"
    e.g. python3 find_photos.py add giza 286141 "Francis Frith, Piramid Besar dan Sphinx, Giza, 1858"

Then LOOK at the image (Read the jpg) before using it: no faces or figures in prophet scenes,
no modern Israel framing (Palestine rule), nothing misleading about where a story happened.
Follows redirects: The Met serves images from images2.metmuseum.org since Dec 2026.
Uses the v1.1 search endpoint (the v1 search was retired on 1 Oct 2026). Network via curl.
"""
import sys, os, json, subprocess, urllib.parse
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTO_DIR = os.environ.get("JS_PHOTOS", os.path.join(os.environ.get("JS_ASSETS", os.path.join(HERE, "..", "..", "assets")), "photos"))
API = "https://collectionapi.metmuseum.org/public/collection"

def get(u):
    r = subprocess.run(["curl", "-sL", "-m", "30", u], capture_output=True, text=True).stdout
    try: return json.loads(r)
    except Exception: return {}

def obj(i): return get(f"{API}/v1/objects/{i}")

def search(queries, limit=25):
    for q in queries:
        ids = get(f"{API}/v1.1/search?hasImages=true&limit={limit}&q=" + urllib.parse.quote(q)).get("objectIDs") or []
        print("==", q)
        with ThreadPoolExecutor(8) as ex:
            for o in ex.map(obj, ids):
                if o.get("isPublicDomain") and o.get("primaryImage"):
                    print(o["objectID"], "|", o["title"][:70], "|", (o.get("artistDisplayName") or "")[:24], "|",
                          o.get("objectDate"), "|", o.get("classification"))

def add(key, oid, credit_bm):
    from PIL import Image
    o = obj(oid)
    if not (o.get("isPublicDomain") and o.get("primaryImage")):
        sys.exit("Not public domain or no image; pick another object.")
    os.makedirs(PHOTO_DIR, exist_ok=True)
    slug = "".join(ch if ch.isalnum() else "-" for ch in o["title"].lower())[:40].strip("-")
    fn = f"met-{oid}-{slug}.jpg"; tmp = os.path.join(PHOTO_DIR, "_dl.jpg")
    subprocess.run(["curl", "-sfL", "-m", "120", "-o", tmp, o["primaryImage"]], check=True)
    im = Image.open(tmp).convert("RGB"); im.thumbnail((1600, 1600)); im.save(os.path.join(PHOTO_DIR, fn), quality=86)
    os.remove(tmp)
    reg_p = os.path.join(PHOTO_DIR, "photos.json")
    reg = json.load(open(reg_p)) if os.path.exists(reg_p) else {}
    reg[key] = {"file": fn, "met_id": int(oid), "title": o["title"], "artist": o.get("artistDisplayName", ""),
                "date": o.get("objectDate", ""), "credit_bm": credit_bm, "people": None,
                "source": "The Metropolitan Museum of Art, Open Access", "licence": "CC0 (public domain)",
                "url": f"https://www.metmuseum.org/art/collection/search/{oid}"}
    json.dump(reg, open(reg_p, "w"), ensure_ascii=False, indent=1)
    print("added", key, "->", os.path.join(PHOTO_DIR, fn), "(set people: true/false after looking at it)")

if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    if sys.argv[1] == "search": search(sys.argv[2:])
    elif sys.argv[1] == "add": add(sys.argv[2], sys.argv[3], sys.argv[4])
    else: sys.exit(__doc__)
