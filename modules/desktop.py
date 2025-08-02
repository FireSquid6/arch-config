from .pkgmodule import PkgListModule


class DesktopModule(PkgListModule):
    def __init__(self) -> None:

        super().__init__("desktop", True, "1.0", "desktop")
