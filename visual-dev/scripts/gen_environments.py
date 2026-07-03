"""McCracken Saga environment concept art generation.

Queues 16 jobs (8 locations x wide+detail) on the local ComfyUI server.
Pattern copied from gen_roster_sheets.py. Fixed seeds 5001-5016 assigned
in brief-file order (wide then detail per location):

  seed 5001  triple_floating_islands_wide      1216x832
  seed 5002  triple_floating_islands_detail    1024x1024
  seed 5003  mccracken_city_wide               1216x832
  seed 5004  mccracken_city_detail             1024x1024
  seed 5005  dragon_shadow_fortress_wide       1216x832
  seed 5006  dragon_shadow_fortress_detail     1024x1024
  seed 5007  kung_key_wide                     1216x832
  seed 5008  kung_key_detail                   1024x1024
  seed 5009  family_estate_wide                1216x832
  seed 5010  family_estate_detail              1024x1024
  seed 5011  red_fox_inn_wide                  1216x832
  seed 5012  red_fox_inn_detail                1024x1024
  seed 5013  grasslands_of_terror_wide         1216x832
  seed 5014  grasslands_of_terror_detail       1024x1024
  seed 5015  darkelf_hollow_wide               1216x832
  seed 5016  darkelf_hollow_detail             1024x1024
"""
import json, time, urllib.request

API = "http://127.0.0.1:8188"

NEG = ("lowres, bad anatomy, text, error, worst quality, low quality, "
       "signature, watermark, blurry, 1girl, 1boy, people, realistic, "
       "photograph, 3d")

# slug: (wide_prompt, detail_prompt)  -- prompts verbatim from environment-briefs.md
ENVIRONMENTS = {
    "triple_floating_islands": (
        "no humans, scenery, three floating crescent islands suspended in sky, "
        "marble architecture, levistone crystal pillars glowing pale blue, "
        "bridges of light connecting islands, bioluminescent whales drifting in "
        "background, golden hour lighting, lavender starlight grass gardens, "
        "radiant runes visible on light-bridges, aerial perspective, "
        "masterpiece, high score, great score, absurdres, anime style",
        "no humans, scenery, levistone crystal garden, bioluminescent starlight "
        "grass, towering marble columns, radiant blue glow, intricate runes "
        "carved into stone, sky visible through arches, ethereal mist rising "
        "from garden floor, golden light filtering through carved railings, "
        "masterpiece, high score, great score, absurdres, anime style"),
    "mccracken_city": (
        "no humans, scenery, floating city sprawling across marble tiers, "
        "sky-iron and levistone construction, central towering spire, "
        "iridescent white-silver geometry, phoenix sigil mosaic visible in "
        "plaza, golden city lights, luminescent water aqueducts, gem-battery "
        "conduits glowing faintly, eternal golden hour sky, "
        "masterpiece, high score, great score, absurdres, anime style",
        "no humans, scenery, grand spire interior, towering ice-blue levistone "
        "pillars, sky-iron balconies overlooking city below, phoenix crest in "
        "stone relief, gem-battery lanterns casting ethereal glow, intricate "
        "inlaid runes, master craftsmanship, "
        "masterpiece, high score, great score, absurdres, anime style"),
    "dragon_shadow_fortress": (
        "no humans, scenery, fortress carved into cliff-face, basalt grey "
        "stone, sky-iron reinforced walls, watchtowers overlooking grasslands, "
        "cold-blue magical brazier flames visible, phoenix banners whipping in "
        "wind, harsh lighting, three-arches wind monument at gate, dramatic "
        "shadows, masterpiece, high score, great score, absurdres, anime style",
        "no humans, scenery, fortress courtyard, grey basalt walls, iron "
        "braziers burning cold blue flame, phoenix banner rippling overhead, "
        "carved stone floor with tactical maps, sky-iron chains and "
        "reinforcement bands, harsh military lighting, "
        "masterpiece, high score, great score, absurdres, anime style"),
    "kung_key": (
        "no humans, scenery, craftsman city sprawling down canyon, terracotta "
        "and cream stone, river flowing through center, arched bridges, forge "
        "light glowing orange-red in workshops, market plazas, tall guild "
        "banner-poles, apprenticeship halls with open courtyards, warm golden "
        "lighting, masterpiece, high score, great score, absurdres, anime style",
        "no humans, scenery, massive forge interior, orange and red flame "
        "reflected in marble floor, anvils arranged in rows, wooden apprentice "
        "benches, arched ceiling ribbed with sky-iron beams, guild insignia "
        "carved above entrance, warm forgelight and cool shadow, "
        "masterpiece, high score, great score, absurdres, anime style"),
    "family_estate": (
        "no humans, scenery, noble manor on highlands, pale limestone and dark "
        "timber, neo-gothic turrets and pointed arches, formal forecourt with "
        "phoenix fountain, terraced gardens, rolling countryside, cool morning "
        "light, masterpiece, high score, great score, absurdres, anime style",
        "no humans, scenery, grand vaulted chamber, ribbed stone ceiling, "
        "gothic pointed-arch windows with phoenix stained glass, rose-gold "
        "gem-battery flames in ceremonial braziers, polished stone floor with "
        "ritual inlays, carved oak paneling, solemn lighting, "
        "masterpiece, high score, great score, absurdres, anime style"),
    "red_fox_inn": (
        "no humans, scenery, frontier inn exterior, timber-framed tavern, warm "
        "amber light spilling from windows, red fox sign hanging above "
        "entrance, weathered wooden shutters, flagstone base, trading post "
        "nearby, golden hour light, "
        "masterpiece, high score, great score, absurdres, anime style",
        "no humans, scenery, tavern interior, dark oak bar counter, roaring "
        "stone hearth with golden flames, hanging oil lamps casting amber "
        "light, pewter tankards on shelves, rolled maps and artifact gear, "
        "wooden fox carving above mantle, candlelit corners, warm intimate "
        "atmosphere, masterpiece, high score, great score, absurdres, anime style"),
    "grasslands_of_terror": (
        "no humans, scenery, vast grassland of terror, dry golden plains "
        "stretching to horizon, skeletal twisted trees, bone-white and ash "
        "grey, distant rock formations and creature lairs, bruised storm sky, "
        "harsh golden and purple lighting, detritus of old battles, "
        "masterpiece, high score, great score, absurdres, anime style",
        "no humans, scenery, vast canyon mouth cutting deep into earth, "
        "cracked basalt rim, bone totems marking tribal territory, jagged rock "
        "formations, ominous wind effect visible in dust, purple-grey ominous "
        "sky, harsh contrast lighting, wasteland aesthetic, "
        "masterpiece, high score, great score, absurdres, anime style"),
    "darkelf_hollow": (
        "no humans, scenery, subterranean dark elf cavern, obsidian and "
        "malachite walls, bioluminescent fungi purple and teal, towering "
        "organic-carved pillars, mystical mist rising from floor, eldritch "
        "magic circles on stone, spectral green luminescence, deep cavern "
        "aesthetic, cursed atmosphere, "
        "masterpiece, high score, great score, absurdres, anime style",
        "no humans, scenery, circular arcane chamber, levitating crystalline "
        "formations arranged in circle, captured elemental energies creating "
        "aurora, malachite floor with complex spell-circles, walls covered in "
        "eldritch symbols, sickly spectral green and teal light, mist swirling "
        "around crystals, supernatural and ominous, "
        "masterpiece, high score, great score, absurdres, anime style"),
}

# Build job list in file order: wide then detail per location, seeds 5001+
JOBS = []  # (label, prompt, seed, width, height, prefix)
seed = 5001
for slug, (wide, detail) in ENVIRONMENTS.items():
    JOBS.append((f"{slug}_wide", wide, seed, 1216, 832,
                 f"mccracken/environments/{slug}_wide"))
    seed += 1
    JOBS.append((f"{slug}_detail", detail, seed, 1024, 1024,
                 f"mccracken/environments/{slug}_detail"))
    seed += 1

def workflow(prompt, neg, seed, width, height, prefix):
    return {
        "1": {"class_type": "CheckpointLoaderSimple",
              "inputs": {"ckpt_name": "animagineXL40_v4Opt.safetensors"}},
        "2": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["1", 1], "text": prompt}},
        "3": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["1", 1], "text": neg}},
        "4": {"class_type": "EmptyLatentImage",
              "inputs": {"width": width, "height": height, "batch_size": 2}},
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

def wait(pid, label, timeout=3600):
    t0 = time.time()
    while time.time() - t0 < timeout:
        time.sleep(15)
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
for label, prompt, seed, width, height, prefix in JOBS:
    wf = workflow(prompt, NEG, seed, width, height, prefix)
    pid = post(wf)
    print(f"[{label}] queued as {pid} (seed {seed}, {width}x{height})", flush=True)
    all_files[label] = wait(pid, label)

print("ALL DONE")
print(json.dumps(all_files, indent=2))
