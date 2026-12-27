import time
import torch


def main():
    print("PyTorch version:", torch.__version__)
    cuda_available = torch.cuda.is_available()
    print("CUDA available:", cuda_available)

    if cuda_available:
        device = torch.device("cuda")
        gpu_name = torch.cuda.get_device_name(0)
        props = torch.cuda.get_device_properties(0)
        vram_gb = props.total_memory / (1024 ** 3)
        print(f"GPU: {gpu_name} ({vram_gb:.2f} GB VRAM)")
    else:
        device = torch.device("cpu")
        print("Running on CPU (aktifkan GPU di Runtime -> Change runtime type)")

    # Quick matmul benchmark
    size = 4096 if cuda_available else 1024
    a = torch.randn(size, size, device=device)
    b = torch.randn(size, size, device=device)

    if cuda_available:
        torch.cuda.synchronize()
    start = time.time()
    c = torch.matmul(a, b)
    if cuda_available:
        torch.cuda.synchronize()
    elapsed = time.time() - start

    print(f"Matmul {size}x{size} selesai dalam {elapsed:.4f} detik (mean={c.mean().item():.4f})")


if __name__ == "__main__":
    main()
