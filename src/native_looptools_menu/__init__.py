from . import (
    ui,
)

#### ------------------------------ REGISTRATION ------------------------------ ####

modules = [
    ui,
]


def register():
    for module in modules:
        module.register()


def unregister():
    for module in reversed(modules):
        module.unregister()
