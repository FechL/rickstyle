# Shows which GPU Blender can use.  blender -b -P check_gpu.py     (RENDER_BLENDER.bat does not need this; it is just a check)
import bpy
print('Blender', bpy.app.version_string)
p = bpy.context.preferences.addons['cycles'].preferences
for be in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI', 'METAL'):
    try:
        p.compute_device_type = be; p.refresh_devices() if hasattr(p, 'refresh_devices') else p.get_devices()
        g = [d.name for d in p.devices if d.type != 'CPU']
        print(be, '->', g if g else 'no GPU')
    except Exception as e: print(be, '-> not available')
