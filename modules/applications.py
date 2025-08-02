from .pkgmodule import PkgListModule


class ApplicationsModule(PkgListModule):
    def __init__(self) -> None:
        super().__init__("applications", True, "1.0", "applications")
