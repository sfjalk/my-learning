import os
import torch
from torchvision import transforms
from torchvision.datasets import ImageFolder
from torch.utils.data import DataLoader
import matplotlib.pyplot as plt


def main():
    root = os.path.join('data', 'hymenoptera_data', 'train')
    transform = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor()
    ])

    dataset = ImageFolder(root, transform=transform)

    print('class_to_idx:', dataset.class_to_idx)
    print('dataset length:', len(dataset))

    # show a sample
    img, label = dataset[0]
    print('sample label (int):', label)

    # tensor -> numpy for plotting
    img_np = img.permute(1, 2, 0).numpy()
    plt.imshow(img_np)
    plt.title(f'label={label} ({list(dataset.class_to_idx.keys())[list(dataset.class_to_idx.values()).index(label)]})')
    plt.axis('off')
    plt.show()

    # simple dataloader batch
    loader = DataLoader(dataset, batch_size=8, shuffle=True)
    batch_imgs, batch_labels = next(iter(loader))
    print('batch imgs shape:', batch_imgs.shape)
    print('batch labels:', batch_labels.tolist())


if __name__ == '__main__':
    main()
