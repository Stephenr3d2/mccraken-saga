import json, time, urllib.request, sys

API = "http://127.0.0.1:8188"

QUALITY = "masterpiece, high score, great score, absurdres"
NEG = ("lowres, bad anatomy, bad hands, text, error, missing fingers, extra digits, "
       "fewer digits, cropped, worst quality, low quality, low score, bad score, "
       "average score, signature, watermark, username, blurry, multiple views, "
       "multiple characters, 2boys, 2girls, realistic, photograph, 3d")

CHARS = {
    "aodh": (
        "1boy, solo, full body, standing, young man, copper hair, short wavy hair, "
        "amber eyes, confident gentle smile, fantasy enchanter, artificer, "
        "dark blue coat with gold trim, leather smith apron, fingerless gloves, "
        "belt with glowing rune-carved crystal gems, gem gadgets, golden magic runes floating, "
        "noble bearing, lean build, simple white background, character concept art, "
        + QUALITY, 1001),
    "eamon": (
        "1boy, solo, full body, standing, young man, auburn hair, shoulder-length hair, "
        "sea-green eyes, melancholic calm expression, gothic nautical fantasy, "
        "deep blue tunic, flowing sea-silk cloak, white gold locket necklace, "
        "spiral conch shell at hip, coastal lord, bare sandy feet on stone pier, "
        "moody seaside lighting, simple white background, character concept art, "
        + QUALITY, 1002),
    "riven": (
        "1girl, solo, full body, standing, young woman, copper red hair, long braid, "
        "grey eyes, stern focused expression, sword master, dual wielding, "
        "two iron longswords, practical dark leather armor, crimson sash, "
        "athletic build, battle-ready stance, knight instructor, "
        "simple white background, character concept art, " + QUALITY, 1003),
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
            continue  # server busy mid-generation; keep waiting
        if pid in h:
            entry = h[pid]
            status = entry.get("status", {})
            if status.get("status_str") == "error":
                print(f"[{label}] ERROR:", json.dumps(status)[:2000]); return []
            files = []
            for node in entry.get("outputs", {}).values():
                for img in node.get("images", []):
                    files.append(img["filename"])
            if files:
                print(f"[{label}] done in {int(time.time()-t0)}s: {files}")
                return files
    print(f"[{label}] TIMEOUT"); return []

all_files = {}
for name, (prompt, seed) in CHARS.items():
    wf = workflow(prompt, NEG, seed, f"mccracken/{name}")
    pid = post(wf)
    print(f"[{name}] queued as {pid}")
    all_files[name] = wait(pid, name)

print(json.dumps(all_files))
