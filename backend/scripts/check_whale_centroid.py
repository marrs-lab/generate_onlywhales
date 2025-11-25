import torch


def main():
    centroid = torch.load("../backend/whale_species_centroid.pt")
    print(f"Shape: {centroid.shape}")
    print(f"Data type: {centroid.dtype}")
    print(f"Device: {centroid.device}")
    print(f"Min value: {centroid.min().item()}")
    print(f"Max value: {centroid.max().item()}")
    print(f"Mean value: {centroid.mean().item()}")

    # Show first few values
    print(f"\nFirst 10 values: {centroid[0, :10]}")


if __name__ == "__main__":
    main()
