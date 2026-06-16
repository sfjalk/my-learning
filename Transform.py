from PIL import Image
from torchvision import transforms
from torch.utils.tensorboard import SummaryWriter
img_path = 'data/hymenoptera_data/train/ants/0013035.jpg'
img = Image.open(img_path)

#1.transforms该如何使用
#2.transforms.ToTensor()的作用是什么，为什么要把图片转成tensor，tensor和PIL图片有什么区别。
tensor_trans=transforms.ToTensor()
#将图片转成tensor
tensor_img=tensor_trans(img)


writer=SummaryWriter("logs")

writer.add_image("Tensor_img",tensor_img)
writer.close()