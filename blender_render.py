"""
Starter script Blender Python (bpy) untuk render GPU di Google Colab.
Jalankan lewat:
    blender --background --python blender_render.py -- --output preview.png --samples 32
"""
import argparse
import sys
import bpy


def parse_args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    else:
        argv = []
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="preview.png")
    parser.add_argument("--samples", type=int, default=32)
    parser.add_argument("--res-x", type=int, default=640)
    parser.add_argument("--res-y", type=int, default=360)
    return parser.parse_args(argv)


def configure_gpu(scene, samples, res_x, res_y, output_path):
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = output_path

    # Aktifkan GPU CUDA / OPTIX jika tersedia
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.get_devices()
    for backend in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = backend
            gpu_found = False
            for d in prefs.devices:
                if d.type == backend:
                    d.use = True
                    gpu_found = True
            if gpu_found:
                scene.cycles.device = "GPU"
                print(f"[Blender] Render menggunakan GPU ({backend})")
                return
        except Exception:
            continue

    scene.cycles.device = "CPU"
    print("[Blender] GPU tidak ditemukan, fallback ke CPU")


def main():
    args = parse_args()
    scene = bpy.context.scene
    configure_gpu(scene, args.samples, args.res_x, args.res_y, args.output)
    bpy.ops.render.render(write_still=True)
    print(f"[Blender] Selesai render ke {args.output}")


if __name__ == "__main__":
    main()
