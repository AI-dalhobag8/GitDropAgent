import torch

# 1. CUDA 사용 가능 여부 확인 
is_available = torch.cuda.is_available()
print(f"CUDA 사용 가능 여부: {is_available}")

# 2. 디바이스 설정  - torch용
device = torch.device("cuda" if is_available else "cpu")
print(f"설정된 디바이스: {device}")
#device = torch.device(f"device info : {}")


# 3. GPU 상세 정보 및 텐서 연산 테스트
if is_available:
    # 현재 GPU 이름 및 개수 확인
    print(f"사용 가능한 GPU 개수: {torch.cuda.device_count()}")
    print(f"현재 GPU 이름: {torch.cuda.get_device_name(0)}")
    print(f"PyTorch CUDA 버전: {torch.version.cuda}")
    print(f"cuDNN 버전: {torch.backends.cudnn.version()}")

    # 실제 GPU 메모리 할당 및 연산 테스트
    x = torch.tensor([1.0, 2.0, 3.0], device=device)
    y = x * 2
    print(f"GPU 연산 결과: {y} (장치: {y.device})")
else:
    print("GPU를 찾을 수 없어 CPU 모드로 실행됩니다.")