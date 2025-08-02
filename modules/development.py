from .pkgmodule import PkgListModule


class DevelopmentModule(PkgListModule):
    def __init__(self) -> None:
        super().__init__("development", True, "1.0", "development")

