import bpy

OPERATORS = (
    ("mesh.bridge", "Bridge Edge Loops"),  # not implemented
    ("mesh.circularize", "To Circle"),
    ("mesh.curve_edge_loops_between_selected", "Curve Edge Loops Between Selected"),
    ("mesh.flatten", "Flatten"),
    ("mesh.fit_edge_loops_to_annotation", "Fit Edge Loops To Annotation"),
    ("mesh.loft", "Loft"),  # not implemented
    ("mesh.relax_edge_loops", "Relax Edge Loops"),
    ("mesh.space_edge_loops_evenly", "Space Edge Loops Evenly"),
)


class VIEW3D_MT_native_looptools_menu(bpy.types.Menu):
    bl_idname = "VIEW3D_MT_native_looptools_menu"
    bl_label = "LoopTools (Native)"

    def draw(self, context):
        layout = self.layout

        mesh_ops = set(dir(bpy.ops.mesh))
        available = [(op, text) for op, text in OPERATORS if op.split(".", 1)[1] in mesh_ops]

        # Draw each from OPERATORS
        for op, text in available:
            layout.operator(op, text=text)

        if not available:
            layout.label(text="No native LoopTools operators found", icon="INFO")


def menu_func(self, context):
    self.layout.menu(VIEW3D_MT_native_looptools_menu.bl_idname)
    self.layout.separator()


classes = [VIEW3D_MT_native_looptools_menu]


def register():
    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.VIEW3D_MT_edit_mesh_context_menu.prepend(menu_func)


def unregister():
    bpy.types.VIEW3D_MT_edit_mesh_context_menu.remove(menu_func)

    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
