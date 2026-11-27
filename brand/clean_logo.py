import sys
from PIL import Image
import numpy as np

def clean(path_in, path_out, white_thresh=235, feather=18):
    img = Image.open(path_in).convert("RGBA")
    arr = np.array(img).astype(np.float32)
    rgb = arr[:, :, :3]
    # "whiteness" = how close each pixel is to pure white
    whiteness = rgb.min(axis=2)
    # alpha: 0 where pure white/near-white background, 255 where clearly colored/dark (the art)
    alpha = np.clip((white_thresh - whiteness) / (white_thresh - (white_thresh - feather)) * 255, 0, 255)
    alpha = np.where(whiteness >= white_thresh, 0, np.where(whiteness <= white_thresh - feather, 255, alpha))
    arr[:, :, 3] = alpha
    out = Image.fromarray(arr.astype(np.uint8), mode="RGBA")
    out.save(path_out)
    print(f"saved {path_out}  size={out.size}")

if __name__ == "__main__":
    clean(sys.argv[1], sys.argv[2])
