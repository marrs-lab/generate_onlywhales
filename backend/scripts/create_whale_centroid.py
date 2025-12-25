import os
import torch
from PIL import Image
from transformers import CLIPProcessor, CLIPModel

# Set up device
device = "mps" if torch.backends.mps.is_available() else "cpu"

# Load CLIP model
print("Loading CLIP model...")
model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32").to(device)
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
print(f"Model loaded on {device}")


def load_images_from_folder(folder_path):
    """Load all images from a folder and return PIL Images."""
    images = []
    filenames = []

    supported_extensions = {".jpg", ".JPG"}

    for file in sorted(os.listdir(folder_path)):
        file_ext = os.path.splitext(file)[1].lower()
        if file_ext not in supported_extensions:
            continue

        try:
            img_path = os.path.join(folder_path, file)
            image = Image.open(img_path).convert("RGB")
            images.append(image)
            filenames.append(file)
        except Exception as e:
            print(f"Skipping {file}: {e}")

    print(f"Loaded {len(images)} images from {folder_path}")
    return images, filenames


def compute_clip_embeddings(images):
    """Compute CLIP embeddings for a list of PIL Images."""
    with torch.no_grad():
        inputs = processor(images=images, return_tensors="pt", padding=True).to(device)
        image_features = model.get_image_features(**inputs)
        image_features /= image_features.norm(dim=-1, keepdim=True)
    return image_features


def compute_species_centroid(species_folder):
    """Compute the centroid (mean embedding) of all images in a folder."""
    images, filenames = load_images_from_folder(species_folder)
    if not images:
        raise ValueError(f"No valid images found in {species_folder}")

    embeddings = compute_clip_embeddings(images)
    centroid = embeddings.mean(dim=0, keepdim=True)

    print(f"Computed centroid from {len(images)} images")
    print(f"Centroid shape: {centroid.shape}")

    return centroid


def save_centroid(centroid, output_path):
    """Save centroid tensor to a .pt file."""
    torch.save(centroid.cpu(), output_path)
    print(f"Centroid saved to {output_path}")


def main():
    SPECIES_FOLDER = "../../../app_whales_images/download"  # Folder containing reference whale images
    OUTPUT_FILE = "../whale_species_centroid.pt"  # Will save to backend/

    script_dir = os.path.dirname(os.path.abspath(__file__))
    species_folder_path = os.path.join(script_dir, SPECIES_FOLDER)
    output_path = os.path.join(script_dir, OUTPUT_FILE)

    print(f"Species folder: {species_folder_path}")
    print(f"Output path: {output_path}")

    centroid = compute_species_centroid(species_folder_path)
    save_centroid(centroid, output_path)

    print("Centroid computation complete!")


if __name__ == "__main__":
    main()
