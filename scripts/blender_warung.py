import bpy, math
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
def mat(n,c):
 m=bpy.data.materials.new(n); m.use_nodes=True; m.node_tree.nodes["Principled BSDF"].inputs[0].default_value=(*c,1); return m
def box(n,loc,scale,c):
 bpy.ops.mesh.primitive_cube_add(location=loc); o=bpy.context.object; o.name=n; o.scale=scale; o.data.materials.append(mat(n,c)); return o
def sph(n,loc,scale,c):
 bpy.ops.mesh.primitive_uv_sphere_add(location=loc); o=bpy.context.object; o.name=n; o.scale=scale; o.data.materials.append(mat(n,c)); return o
box("tanah",(0,0,-0.1),(8,6,0.1),(0.35,0.6,0.25))
box("warung",(0,2,1.2),(2.6,1.2,1.2),(0.85,0.65,0.35))
box("atap",(0,2,2.7),(3,1.6,0.25),(0.75,0.2,0.12))
box("pintu",(-0.8,0.75,1),(0.45,0.08,1),(0.35,0.2,0.1))
box("meja",(0.9,0.6,0.55),(1.1,0.45,0.08),(0.55,0.35,0.18))
for i,c in enumerate([(1,0.2,0.2),(1,0.6,0.1),(1,0.9,0.2),(0.2,0.8,0.3),(0.2,0.5,1)]):
 sph(f"toples{i}",(0.3+i*0.35,0.55,0.85),(0.14,0.14,0.22),c)
# Kempling
sph("badan",(-1.6,-0.8,0.65),(0.55,0.45,0.5),(1,1,1))
sph("kepala",(-1.6,-1.25,1.25),(0.32,0.3,0.32),(1,1,1))
sph("jengger",(-1.6,-1.25,1.62),(0.16,0.28,0.2),(1,0.05,0.05))
bpy.ops.mesh.primitive_cone_add(location=(-1.6,-1.65,1.2),rotation=(math.radians(90),0,0)); o=bpy.context.object; o.scale=(0.16,0.16,0.28); o.data.materials.append(mat("paruh",(1,0.5,0)))
for i,c in enumerate([(1,0,0),(1,0.5,0),(1,0.9,0),(0,0.8,0.3),(0,0.4,1)]):
 bpy.ops.mesh.primitive_cone_add(location=(-2.05+i*0.22,-0.25,1.15),rotation=(math.radians(-35),0,math.radians(-25+i*12)))
 o=bpy.context.object; o.scale=(0.13,0.13,0.65); o.data.materials.append(mat(f"ekor{i}",c))
# koin
bpy.ops.mesh.primitive_cylinder_add(location=(-1.05,-1.45,0.75),rotation=(math.radians(90),0,0)); o=bpy.context.object; o.scale=(0.28,0.28,0.05); o.data.materials.append(mat("koin",(1,0.75,0.1)))
# pohon pisang
box("batang",(3.2,1.5,1.2),(0.18,0.18,1.2),(0.25,0.55,0.2))
for i in range(6):
 sph(f"daun{i}",(3.2+math.cos(i)*0.9,1.5+math.sin(i)*0.9,2.6),(0.9,0.25,0.12),(0.15,0.7,0.25))
bpy.ops.object.light_add(type='SUN',location=(4,-4,8)); bpy.context.object.data.energy=6
bpy.ops.object.camera_add(location=(0,-13,4.5),rotation=(math.radians(70),0,0))
bpy.context.scene.camera=bpy.context.object
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=32; s.cycles.device='CPU'; s.render.resolution_x=720; s.render.resolution_y=1280; s.render.filepath='/tmp/warung-kempling.png'
bpy.ops.render.render(write_still=True)
try:
 import addon_utils; addon_utils.enable("io_scene_gltf2",default_set=True)
 bpy.ops.export_scene.gltf(filepath="/tmp/warung-kempling.glb",export_format="GLB")
except Exception as e:
 print("GLB_FAIL",e); open("/tmp/warung-kempling.glb","wb").write(b"GLB_FAIL")
print("RENDER_OK")
