#!/usr/bin/env python3
"""
Fetches 250 genuine hospital radiographs (220 test + 30 train_val) from
timm/nih-chest-xray-14 via HuggingFace Datasets Server API into ./dataset_real_nih/
with gentle rate-limited pagination so all 8 target diseases + No Finding are well-represented.
"""
import io
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import requests
import pandas as pd
from PIL import Image

DEST_DIR = Path("./dataset_real_nih")
IMG_DIR = DEST_DIR / "images"
IMG_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR = Path("./data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

TARGET_CLASSES = [
    "Effusion", "Atelectasis", "Infiltration", "Pneumothorax",
    "Nodule", "Consolidation", "Cardiomegaly", "Mass", "No Finding"
]

def fetch_batch(split, offset, length=100):
    url = f"https://datasets-server.huggingface.co/rows?dataset=timm/nih-chest-xray-14&config=default&split={split}&offset={offset}&length={length}"
    for attempt in range(6):
        try:
            r = requests.get(url, timeout=25)
            if r.status_code == 200:
                return r.json().get("rows", [])
            elif r.status_code == 429:
                time.sleep(2.0 * (attempt + 1))
                continue
        except Exception:
            pass
        time.sleep(1.0 * (attempt + 1))
    return []

def download_image(item):
    fname, img_url = item
    out_path = IMG_DIR / fname
    if out_path.exists() and out_path.stat().st_size > 1000:
        return True
    for attempt in range(5):
        try:
            r = requests.get(img_url, timeout=25)
            if r.status_code == 200:
                im = Image.open(io.BytesIO(r.content)).convert("L")
                im_256 = im.resize((256, 256), resample=Image.Resampling.BILINEAR)
                im_256.save(out_path)
                return True
            elif r.status_code == 429:
                time.sleep(1.5 * (attempt + 1))
                continue
        except Exception:
            pass
        time.sleep(0.8 * (attempt + 1))
    return False

t0 = time.time()
print("Scanning timm/nih-chest-xray-14 test split sequentially (to avoid HF 429 rate-limits)...")
by_class = {c: [] for c in TARGET_CLASSES}
seen_patients = set()

for off in range(0, 6000, 100):
    rows = fetch_batch("test", off, 100)
    if not rows:
        time.sleep(1.5)
        continue
    for entry in rows:
        row = entry["row"]
        pid = int(row["patient_id"])
        if pid in seen_patients:
            continue
        lbls = row.get("label_names") or []
        lbl_str = "|".join(lbls) if len(lbls) > 0 else "No Finding"
        primary = lbls[0] if len(lbls) > 0 else "No Finding"
        if primary in by_class and len(by_class[primary]) < 40:
            by_class[primary].append((row, lbl_str))
            seen_patients.add(pid)
    counts_str = ", ".join(f"{c[:4]}:{len(v)}" for c, v in by_class.items())
    # Stop once we have >= 15 in every class (or >= 250 total candidates and Mass/Pneumothorax >= 12)
    min_c = min(len(v) for v in by_class.values())
    if min_c >= 20 or (sum(len(v) for v in by_class.values()) >= 260 and min_c >= 12):
        print(f"Reached balanced pool at offset={off}: {counts_str}")
        break
    time.sleep(0.15)

print("\nAvailable unique test patients per primary class:")
for k, v in by_class.items():
    print(f"  {k:15s}: {len(v)}")

# Pick up to 220 balanced unique test patients
selected_test = []
used_pids = set()
# Round-robin across classes up to 220
idx_per_class = {c: 0 for c in TARGET_CLASSES}
while len(selected_test) < 220:
    added_any = False
    for c in TARGET_CLASSES:
        i = idx_per_class[c]
        if i < len(by_class[c]):
            row, lbl_str = by_class[c][i]
            idx_per_class[c] += 1
            pid = int(row["patient_id"])
            if pid not in used_pids:
                selected_test.append((row, lbl_str))
                used_pids.add(pid)
                added_any = True
                if len(selected_test) >= 220:
                    break
    if not added_any:
        break

print(f"Selected {len(selected_test)} balanced unique-patient test records.")

# Fetch 30 disjoint train_val records
train_rows = fetch_batch("train", 0, 100)
selected_train = []
for entry in train_rows:
    row = entry["row"]
    pid = int(row["patient_id"])
    if pid in used_pids:
        continue
    lbls = row.get("label_names") or []
    lbl_str = "|".join(lbls) if len(lbls) > 0 else "No Finding"
    selected_train.append((row, lbl_str))
    used_pids.add(pid)
    if len(selected_train) >= 30:
        break

print(f"Selected {len(selected_train)} disjoint train_val records.")

all_records = [("train_val", r, s) for r, s in selected_train] + [("test", r, s) for r, s in selected_test]
download_tasks = [(f"{r['image_id']}.png", r["image"]["src"]) for _, r, _ in all_records]

t_dl = time.time()
ok_count = 0
with ThreadPoolExecutor(max_workers=6) as ex:
    for ok in ex.map(download_image, download_tasks):
        if ok:
            ok_count += 1
print(f"Downloaded {ok_count}/{len(download_tasks)} real NIH ChestX-ray14 PNGs in {time.time()-t_dl:.1f}s.")

# Build Data_Entry_2017.csv, train_val_list.txt, test_list.txt
meta_rows, train_list, test_list = [], [], []
for split_tag, r, lbl_str in all_records:
    fname = f"{r['image_id']}.png"
    if not (IMG_DIR / fname).exists():
        continue
    meta_rows.append({
        "Image Index": fname,
        "Finding Labels": lbl_str,
        "Follow-up #": r.get("follow_up", 0),
        "Patient ID": int(r["patient_id"]),
        "Patient Age": int(r.get("patient_age", 0)),
        "Patient Gender": r.get("patient_sex", "U"),
        "View Position": r.get("view_position", "PA"),
        "OriginalImage[Width": int(r.get("original_width", 1024)),
        "Height]": int(r.get("original_height", 1024)),
        "OriginalImagePixelSpacing[x": float(r.get("pixel_spacing_x", 0.143)),
        "y]": float(r.get("pixel_spacing_y", 0.143)),
    })
    if split_tag == "train_val":
        train_list.append(fname)
    else:
        test_list.append(fname)

meta_df = pd.DataFrame(meta_rows)
meta_df.to_csv(DEST_DIR / "Data_Entry_2017.csv", index=False)
with open(DEST_DIR / "train_val_list.txt", "w") as f:
    f.write("\n".join(train_list) + "\n")
with open(DEST_DIR / "test_list.txt", "w") as f:
    f.write("\n".join(test_list) + "\n")

test_meta = meta_df[meta_df["Image Index"].isin(test_list)].drop_duplicates(subset=["Patient ID"])
cohort_200 = test_meta.sample(n=min(200, len(test_meta)), random_state=42).sort_values("Image Index").reset_index(drop=True)
exp_df = pd.DataFrame({
    "image_index": cohort_200["Image Index"],
    "patient_id": cohort_200["Patient ID"],
    "finding_labels": cohort_200["Finding Labels"],
    "image_path": [str((IMG_DIR / fn).resolve()) for fn in cohort_200["Image Index"]],
    "split": "official_real_nih_test_subset",
    "seed": 42
})
exp_df.to_csv(DATA_DIR / "real_experimental_subset.csv", index=False)

print("\n=== REAL NIH CHESTX-RAY14 COHORT SUMMARY ===")
print(f"Total metadata rows: {len(meta_df)} (train_val={len(train_list)}, test={len(test_list)})")
print(f"Real experimental subset: {len(exp_df)} images | {exp_df['patient_id'].nunique()} unique patients")
tags = [t.strip() for s in exp_df["finding_labels"] for t in s.split("|")]
print("Tag breakdown in 200 real patients:")
print(pd.Series(tags).value_counts().to_string())
