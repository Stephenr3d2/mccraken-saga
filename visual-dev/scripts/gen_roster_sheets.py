import json, time, urllib.request

API = "http://127.0.0.1:8188"

QUALITY = "masterpiece, high score, great score, absurdres"
BASE_NEG = ("lowres, bad anatomy, bad hands, text, error, missing fingers, extra digits, "
            "fewer digits, cropped, worst quality, low quality, low score, bad score, "
            "average score, signature, watermark, username, blurry, multiple views, "
            "multiple characters, 2boys, 2girls, realistic, photograph, 3d")
MALE_NEG = BASE_NEG + ", 1girl, female, dress, skirt, breasts, feminine, androgynous"
MALE_NEG_SHORTHAIR = MALE_NEG + ", long hair"

# name: (prompt, negative, seed)
ROSTER = {
    # --- Sky branch (Book 1) ---
    "cian": (
        "1boy, solo, full body, standing, male focus, mature man, middle-aged, masculine, "
        "broad shoulders, copper hair with grey streaks, short hair, trimmed beard, amber eyes, "
        "stern dignified expression, royal spellcaster, dark green robes over armored coat, "
        "gold phoenix brooch, spellbook at belt, golden magic runes floating, noble authority, "
        "simple white background, character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4001),
    "caelan": (
        "1boy, solo, full body, standing, male focus, old man, elderly, masculine, "
        "white hair, short hair, full white beard, amber eyes, proud warm smile, "
        "legendary knight baron, ornate plate armor with phoenix engravings, fur-lined cloak, "
        "longsword, veteran hero, weathered face, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4002),
    "ciara": (
        "1girl, solo, full body, standing, young woman, dark brown hair, ponytail, "
        "moss green eyes, determined steadfast expression, shield fighter, "
        "large kite shield, arming sword, sturdy plate and chainmail armor, "
        "blue tabard with gold trim, athletic build, defensive stance, "
        "simple white background, character concept art, " + QUALITY, BASE_NEG, 4003),
    "realtan": (
        "1girl, solo, full body, standing, young woman, silver white hair, long hair, "
        "pale blue eyes, serene mysterious smile, ice mage, frost magic, "
        "floating ice crystals, white and ice-blue mage robes, snowflake embroidery, "
        "crystal-tipped staff, elegant, simple white background, "
        "character concept art, " + QUALITY, BASE_NEG, 4004),
    "cormac": (
        "1boy, solo, full body, standing, male focus, adult man, masculine, "
        "huge muscular build, red hair, short messy hair, thick beard, brown eyes, "
        "boisterous grin, warrior, massive two-handed warhammer over shoulder, "
        "heavy iron armor, fur mantle, gauntlets, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4005),
    "master_blue": (
        "1girl, solo, full body, standing, mature woman, black hair with silver streaks, "
        "hair bun, heterochromia, glowing blue crystal eye, sharp appraising expression, "
        "master enchanter, practical dark work robes with tool belt, arcane instruments, "
        "enchanted monocle chain, blue crystal accents, simple white background, "
        "character concept art, " + QUALITY, BASE_NEG, 4006),
    "sorley": (
        "1boy, solo, full body, standing, male focus, mature man, masculine, burly blacksmith, "
        "grey-streaked dark hair, short hair, thick muscular arms, warm gruff smile, "
        "leather smith apron over rough tunic, heavy gloves, smithing hammer, tongs at belt, "
        "soot smudges, forge craftsman, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4007),
    "ruaidhri": (
        "1boy, solo, full body, standing, male focus, adult man, masculine, knight, "
        "brown hair, short hair, blue eyes, confident friendly smirk, "
        "polished steel plate armor, blue and silver surcoat, longsword and heater shield, "
        "academy knight, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4008),
    "tiernan": (
        "1boy, solo, full body, standing, male focus, adult man, masculine, knight, "
        "black hair, short hair, green eyes, calm serious expression, "
        "steel plate armor with gold filigree, green and silver surcoat, poleaxe, "
        "disciplined bearing, academy knight, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4009),
    "gorlak": (
        "solo, full body, standing, male focus, monster boy, orc warlord, massive muscular "
        "green-skinned orc, large tusks, red war paint, scarred face, fierce snarl, "
        "crude heavy black iron armor, skull trophies on belt, giant battle axe, "
        "menacing, villain, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4010),
    "darkelf_archmage": (
        "1boy, solo, full body, standing, male focus, adult man, dark elf, dark skin, "
        "pointed ears, long white hair, violet glowing eyes, cold cruel smile, archmage, "
        "black and purple ornate robes, floating crystal shards, dark magic aura, "
        "villain, elegant sinister, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG, 4011),
    # --- Sea branch (Book 2) ---
    "muiris": (
        "1boy, solo, full body, standing, male focus, young man, handsome, ethereal, "
        "long dark teal hair, flowing hair, pale skin, glowing sea-blue eyes, "
        "melancholy haunted expression, drowned prince, tattered regal robes, "
        "seaweed and pearl adornments, coral crown, faint ghostly glow, "
        "gothic sea fantasy, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG, 4012),
    "lyra_vael": (
        "1girl, solo, full body, standing, young noblewoman, wavy dark blue hair, "
        "sea-grey eyes, sharp intelligent expression, coastal nobility, "
        "elegant navy and silver gown with practical cut, silver wave-crest pendant, "
        "poised, gothic sea fantasy, simple white background, "
        "character concept art, " + QUALITY, BASE_NEG, 4013),
    "elara_vael": (
        "1girl, solo, full body, standing, ghost girl, spectral woman, translucent, "
        "flowing pale silver hair, very long hair, sorrowful expression, glowing, "
        "bound soul, antique tattered gown, ornate hollow crown floating above her head, "
        "ethereal wisps, tragic ghost, gothic sea fantasy, simple white background, "
        "character concept art, " + QUALITY, BASE_NEG, 4014),
    "kaelen": (
        "1boy, solo, full body, standing, male focus, adult man, masculine, rugged, "
        "weathered privateer captain, dark hair, short hair, stubble, roguish grin, "
        "long sea captain coat, mechanical metal prosthetic left arm, glowing blue metal arm, "
        "cutlass at hip, boots, gothic sea fantasy, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4015),
    "tobin": (
        "1boy, solo, full body, standing, male focus, adult man, lean scholar, "
        "sandy brown hair, short hair, spectacles, thoughtful expression, "
        "scribe advisor, practical travel clothes, satchel of scrolls and ledgers, "
        "quill behind ear, short sword at belt, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4016),
    "sorcha": (
        "1girl, solo, full body, standing, young woman, healer, soft auburn hair, "
        "side braid, kind hazel eyes, gentle smile, white and green healer robes, "
        "herb satchel, glowing golden healing light in cupped hands, "
        "warm presence, simple white background, "
        "character concept art, " + QUALITY, BASE_NEG, 4017),
    "harlowe": (
        "1boy, solo, full body, standing, male focus, mature man, thin, "
        "slicked grey hair, short hair, goatee, shrewd calculating smile, "
        "wealthy merchant lord, rich burgundy doublet, gold rings, spice-trade schemer, "
        "ledger in hand, villainous noble, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4018),
    # --- Crown branch (Blade and Crown) ---
    "theo": (
        "1boy, solo, full body, standing, male focus, teenage boy, 17 years old, prince, "
        "golden blond hair, short hair, hazel eyes, earnest determined expression, "
        "royal training garb, crimson and gold, golden sun emblem, practice longsword, "
        "athletic, youthful, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4019),
    "varek": (
        "1boy, solo, full body, standing, male focus, mature man, masculine, grizzled "
        "veteran captain, scarred face, grey-brown short hair, hard stern eyes, "
        "heavy infantry plate armor, crimson cloak with golden sun emblem, longsword, "
        "battle-worn, disciplined, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4020),
    "ilona": (
        "1girl, solo, full body, standing, mature woman, ranger commander, "
        "ash-blonde hair, tied back, sharp grey-green eyes, no-nonsense expression, "
        "dark green leather ranger armor, hooded cloak, longbow and quiver, "
        "twin daggers, capable veteran, simple white background, "
        "character concept art, " + QUALITY, BASE_NEG, 4021),
    "corin": (
        "1boy, solo, full body, standing, male focus, adult man, masculine, "
        "shaved head, dark skin, brawny ex-gladiator, arena scars, watchful loyal expression, "
        "bodyguard, practical hardened leather and steel armor, crimson sash, "
        "short sword and buckler, simple white background, "
        "character concept art, " + QUALITY, MALE_NEG_SHORTHAIR, 4022),
}

def workflow(prompt, neg, seed, prefix):
    return {
        "1": {"class_type": "CheckpointLoaderSimple",
              "inputs": {"ckpt_name": "animagineXL40_v4Opt.safetensors"}},
        "2": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["1", 1], "text": prompt}},
        "3": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["1", 1], "text": neg}},
        "4": {"class_type": "EmptyLatentImage",
              "inputs": {"width": 832, "height": 1216, "batch_size": 4}},
        "5": {"class_type": "KSampler", "inputs": {
              "model": ["1", 0], "positive": ["2", 0], "negative": ["3", 0],
              "latent_image": ["4", 0], "seed": seed, "steps": 28, "cfg": 6.0,
              "sampler_name": "euler_ancestral", "scheduler": "normal", "denoise": 1.0}},
        "6": {"class_type": "VAEDecode", "inputs": {"samples": ["5", 0], "vae": ["1", 2]}},
        "7": {"class_type": "SaveImage",
              "inputs": {"images": ["6", 0], "filename_prefix": prefix}},
    }

def post(wf):
    req = urllib.request.Request(API + "/prompt",
        data=json.dumps({"prompt": wf}).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["prompt_id"]

def wait(pid, label, timeout=1800):
    t0 = time.time()
    while time.time() - t0 < timeout:
        time.sleep(10)
        try:
            with urllib.request.urlopen(API + f"/history/{pid}", timeout=15) as r:
                h = json.load(r)
        except Exception:
            continue
        if pid in h:
            entry = h[pid]
            status = entry.get("status", {})
            if status.get("status_str") == "error":
                print(f"[{label}] ERROR:", json.dumps(status)[:2000], flush=True); return []
            files = []
            for node in entry.get("outputs", {}).values():
                for img in node.get("images", []):
                    files.append(img["filename"])
            if files:
                print(f"[{label}] done in {int(time.time()-t0)}s: {files}", flush=True)
                return files
    print(f"[{label}] TIMEOUT", flush=True); return []

all_files = {}
for name, (prompt, neg, seed) in ROSTER.items():
    wf = workflow(prompt, neg, seed, f"mccracken/roster/{name}")
    pid = post(wf)
    print(f"[{name}] queued as {pid}", flush=True)
    all_files[name] = wait(pid, name)

print("ALL DONE")
print(json.dumps(all_files))
