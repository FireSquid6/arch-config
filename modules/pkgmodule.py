from decman import Module
from utils import get_packages_by_category


class PkgListModule(Module):
    def __init__(self, name, enabled, version, category):
        self.loadedPackages = get_packages_by_category(category)

        super().__init__(name=name, enabled=enabled, version=version)

    def pacman_packages(self) -> list[str]:
        if (self.loadedPackages["official"] is None):
            return []

        return self.loadedPackages["official"]

    def aur_packages(self) -> list[str]:
        if (self.loadedPackages["aur"] is None):
            return []

        return self.loadedPackages["aur"]

