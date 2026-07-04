import os
import imageio.v2 as imageio

input_folder = "dds_input"
output_folder = "tga_output"

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

for file in os.listdir(input_folder):
    if file.lower().endswith(".dds"):
        dds_path = os.path.join(input_folder, file)
        tga_path = os.path.join(output_folder, file[:-4] + ".tga")

        image = imageio.imread(dds_path)
        imageio.imwrite(tga_path, image)

print("Done.")
