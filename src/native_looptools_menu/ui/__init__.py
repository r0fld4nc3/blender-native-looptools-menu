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

AVAILABLE_OPERATORS_CACHE: tuple[tuple[str, str], ...] = ()


def get_available_operators() -> tuple[tuple[str, str], ...]:
    """Native operators present in this Blender version."""
    mesh_ops = set(dir(bpy.ops.mesh))
    return tuple((op, text) for op, text in OPERATORS if op.split(".", 1)[1] in mesh_ops)


class VIEW3D_MT_native_looptools_menu(bpy.types.Menu):
    bl_idname = "VIEW3D_MT_native_looptools_menu"
    bl_label = "LoopTools (Native)"

    def draw(self, context):
        layout = self.layout

        # Draw each from AVAILABLE_OPERATORS_CACHE
        for op, text in AVAILABLE_OPERATORS_CACHE:
            layout.operator(op, text=text)

        if not AVAILABLE_OPERATORS_CACHE:
            layout.label(text="No native LoopTools operators found", icon="INFO")


def menu_func(self, context):
    self.layout.menu(VIEW3D_MT_native_looptools_menu.bl_idname)
    self.layout.separator()


classes = [VIEW3D_MT_native_looptools_menu]


def register():
    global AVAILABLE_OPERATORS_CACHE

    for cls in classes:
        bpy.utils.register_class(cls)

    AVAILABLE_OPERATORS_CACHE = get_available_operators()

    bpy.types.VIEW3D_MT_edit_mesh_context_menu.prepend(menu_func)


def unregister():
    global AVAILABLE_OPERATORS_CACHE

    bpy.types.VIEW3D_MT_edit_mesh_context_menu.remove(menu_func)

    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

    AVAILABLE_OPERATORS_CACHE = ()
