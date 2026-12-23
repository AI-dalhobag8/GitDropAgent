import os
import platform
import psutil  # 미설치 시: pip install psutil
import torch

print("=" * 40)
print("1. OS & Python 환경 정보")
print("=" * 40)
print(f"OS           : {platform.system()} {platform.release()} ({platform.machine()})")
print(f"Python 버전  : {platform.python_version()}")
print(f"현재 작업경로: {os.getcwd()}")

print("\n" + "=" * 40)
print("2. 주요 환경 변수 (os.environ) 체크")
print("=" * 40)
# 확인하고 싶은 환경변수 키 목록 (API 키나 CUDA 설정 등)
target_envs = ["PATH", "CUDA_VISIBLE_DEVICES", "CONDA_DEFAULT_ENV", "VIRTUAL_ENV", "OPENAI_API_KEY"]

for key in target_envs:
    val = os.environ.get(key)
    if val:
        # 보안상 API 키 등은 앞부분만 마스킹 출력
        display_val = f"{val[:8]}..." if "KEY" in key or "TOKEN" in key else val
        if key == "PATH":
            display_val = f"설정됨 (항목 {len(val.split(os.pathsep))}개)"
    else:
        display_val = " 미설정 (None)"
    print(f"{key:<22}: {display_val}")

print("\n" + "=" * 40)
print("3. CPU & RAM 정보")
print("=" * 40)
print(f"물리 코어 수 : {psutil.cpu_count(logical=False)}개")
print(f"논리 스레드수: {psutil.cpu_count(logical=True)}개")
ram = psutil.virtual_memory()
print(f"전체 RAM     : {ram.total / (1024**3):.2f} GB (사용 가능: {ram.available / (1024**3):.2f} GB)")

print("\n" + "=" * 40)
print("4. GPU (CUDA / MPS) 정보")
print("=" * 40)
if torch.cuda.is_available():
    gpu_count = torch.cuda.device_count()
    print(f"CUDA 사용 가능:  True (장치 {gpu_count}개)")
    print(f"PyTorch CUDA  : {torch.version.cuda}")
    for i in range(gpu_count):
        props = torch.cuda.get_device_properties(i)
        vram_gb = props.total_memory / (1024**3)
        print(f"  - GPU [{i}]   : {props.name} (VRAM: {vram_gb:.2f} GB)")
elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
    print("Apple MPS 사용 가능:  True (Mac Silicon GPU)")
else:
    print("GPU 사용 가능 :  False (CPU 모드로 동작)")
