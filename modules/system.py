from .pkgmodule import PkgListModule


class SystemModule(PkgListModule):
    def __init__(self) -> None:
        super().__init__("system", True, "1.0", "system")

