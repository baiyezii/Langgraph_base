import torch

"""
验证cudnn是否安装成功
到这个目录下C:/Program Files/NVIDIA GPU Computing Toolkit/CUDA/v12.6/extras/demo_suite
文件夹cmd
deviceQuery.exe
bandwidthTest.exe
"""
print("PyTorch version:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
if torch.cuda.is_available():
    print("CUDA version:", torch.version.cuda)
    print("Number of GPUs:", torch.cuda.device_count())
    print("Current CUDA device:", torch.cuda.current_device())
    print("CUDA device name:", torch.cuda.get_device_name(torch.cuda.current_device()))
    cudnn_version = torch.backends.cudnn.version()
    print(f"cuDNN Version: {cudnn_version}")
