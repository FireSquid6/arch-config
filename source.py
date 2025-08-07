import decman
from modules.system import SystemModule
from modules.desktop import DesktopModule 
from modules.applications import ApplicationsModule
from modules.development import DevelopmentModule
from modules.dotfiles import DotfilesModule


decman.modules += [
    SystemModule(),
    DesktopModule(),
    ApplicationsModule(),
    DotfilesModule(),
    DevelopmentModule(),
]
