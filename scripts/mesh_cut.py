"""Split one source bone in two at a horizontal plane (Blender only).

BodyParts3D fuses the coccyx to the sacrum (FMA16202). The plane is the narrowest section
of the lower sacrum; both faces of the cut are closed with a flat cap, which is not anatomy."""
import bmesh

def cut(mesh,side,height):
 """Keep what is "above" or "below" height (scene metres, Z up)."""
 bm=bmesh.new(); bm.from_mesh(mesh)
 bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,height),plane_no=(0,0,1),clear_outer=side=="below",clear_inner=side=="above")
 rim=[e for e in bm.edges if e.is_boundary]
 caps=bmesh.ops.holes_fill(bm,edges=rim,sides=0)["faces"]
 bmesh.ops.triangulate(bm,faces=caps)
 bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
 bm.to_mesh(mesh); bm.free(); mesh.update()
