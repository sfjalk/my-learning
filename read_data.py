from torch.utils.data import Dataset
from PIL import Image
import os

class MyData(Dataset):
    def __init__(self,root_dir,label_dir):
        self.root_dir=root_dir
        self.label_dir=label_dir
        self.path=os.path.join(root_dir,label_dir)
        # list files inside the label folder (not the root_dir)
        # keep only common image extensions and sort for stable ordering
        self.img_names = sorted([f for f in os.listdir(self.path)
                                 if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
    
    def __getitem__(self,idx):
        img_name = self.img_names[idx]
        img_item_path = os.path.join(self.path, img_name)
        img = Image.open(img_item_path).convert('RGB')
        label = self.label_dir
        return img, label

    def __len__(self):
        return len(self.img_names)