import os
import shutil

# Paths
image_dir = "train/images"
label_dir = "train/labels"

output_pass = "data/train/pass"
output_defect = "data/train/defect"

os.makedirs(output_pass, exist_ok=True)
os.makedirs(output_defect, exist_ok=True)

for img_name in os.listdir(image_dir):
    img_path = os.path.join(image_dir, img_name)

    label_name = img_name.replace(".jpg", ".txt")
    label_path = os.path.join(label_dir, label_name)

    if os.path.exists(label_path):
        shutil.copy(img_path, os.path.join(output_defect, img_name))
    else:
        shutil.copy(img_path, os.path.join(output_pass, img_name))

print("Done!")


