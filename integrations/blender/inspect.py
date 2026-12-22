"""Run with blender --background model.blend --python inspect.py -- scene.json"""
import bpy, json, sys
from pathlib import Path
out=Path(sys.argv[sys.argv.index('--')+1])
graph=bpy.context.evaluated_depsgraph_get()
rows=[]
for obj in bpy.context.scene.objects:
    ob=obj.evaluated_get(graph)
    row=dict(id=obj.name_full,type=ob.type,location=list(ob.matrix_world.translation),
             size=list(ob.dimensions),render=not obj.hide_render)
    if ob.type=='MESH':
        ob.data.calc_loop_triangles()
        row.update(triangles=len(ob.data.loop_triangles),materials=len(ob.material_slots))
    rows.append(row)
with out.open('x',encoding='utf8') as f:
    json.dump(sorted(rows,key=lambda r:r['id']),f)
