import torch

print("torch:", torch.__version__)
print("cuda:", torch.version.cuda)
print("gpu可用:", torch.cuda.is_available())
print("gpu数量:", torch.cuda.device_count())
print("设备:", torch.cuda.get_device_name(0))